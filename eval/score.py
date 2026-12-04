"""Unblind the judge's answers and write the summary for the decision step.

Usage: python3 eval/score.py eval/runs/<run> [answers.json]

Reads <run>/judge_answers.json (the judge's JSON reply), <run>/key.json and
<run>/checks.json. Writes:
  <run>/summary.md         - win rates, swap consistency, sameness, per brief, rule checks
  <run>/decision_input.md  - DECISION_PROMPT + change notes + summary, to paste into the
                             outside AI for the keep / roll back call
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from checks import RULES, failed  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CRITERIA = ["overall", "not_ai_made", "fits_product", "hierarchy", "craft"]


def load_answers(path):
    raw = Path(path).read_text()
    m = re.search(r"\{.*\}", raw, re.S)  # tolerate ```json fences or chatter around it
    return json.loads(m.group(0))


def pct(n, d):
    return f"{100 * n / d:.0f}%" if d else "n/a"


def main():
    run = Path(sys.argv[1]).resolve()
    ans = load_answers(sys.argv[2] if len(sys.argv) > 2 else run / "judge_answers.json")
    key = json.loads((run / "key.json").read_text())
    meta = json.loads((run / "meta.json").read_text())
    checks = json.loads((run / "checks.json").read_text()) if (run / "checks.json").exists() else {}

    # translate every verdict from left/right into A/B
    votes = defaultdict(lambda: {"A": 0, "B": 0, "tie": 0})
    by_brief = defaultdict(lambda: {"A": 0, "B": 0, "tie": 0})
    per_pair = defaultdict(dict)   # (brief, run) -> {cid: overall winner in A/B}
    missing = []
    for cid, k in key["comparisons"].items():
        c = next((x for x in ans.get("comparisons", []) if x.get("id") == cid), None)
        if not c:
            missing.append(cid)
            continue
        for crit in CRITERIA:
            v = str(c.get(crit, "tie")).lower()
            who = k[v] if v in ("left", "right") else "tie"
            votes[crit][who] += 1
            if crit == "overall":
                by_brief[k["brief"]][who] += 1
                per_pair[(k["brief"], k["run"])][cid] = who

    # swap consistency: did the same pair get the same overall winner both ways round?
    agree = total = 0
    for winners in per_pair.values():
        if len(winners) == 2:
            total += 1
            agree += len(set(winners.values())) == 1

    A, B = meta["A"], meta["B"]
    L = [f"# Results: {A} (A, before) vs {B} (B, after)", "",
         f"- Briefs: {len(meta['briefs'])}, runs per brief: {meta['runs']}, "
         f"builder model: {meta['model']}",
         f"- Comparisons judged: {len(key['comparisons']) - len(missing)} of "
         f"{len(key['comparisons'])} (each pair shown twice, sides swapped)"]
    if missing:
        L.append(f"- Missing from the judge's answer: {', '.join(missing)}")
    L += [f"- Swap consistency (same overall winner both ways round): "
          f"{agree} of {total} pairs ({pct(agree, total)})", "",
          "## Win rates", "", "| Criterion | B (after) wins | A (before) wins | Tie |",
          "| --- | --- | --- | --- |"]
    for crit in CRITERIA:
        v = votes[crit]
        n = sum(v.values())
        L.append(f"| {crit} | {v['B']} ({pct(v['B'], n)}) | {v['A']} ({pct(v['A'], n)}) | {v['tie']} |")

    L += ["", "## Overall winner per brief", "", "| Brief | B wins | A wins | Tie |",
          "| --- | --- | --- | --- |"]
    for b in meta["briefs"]:
        v = by_brief[b["id"]]
        L.append(f"| {b['id']} | {v['B']} | {v['A']} | {v['tie']} |")

    sets = ans.get("sets", {})
    L += ["", "## Sameness across briefs (1 = all different, 5 = one template)", ""]
    for name, version in key["sets"].items():
        s = sets.get(name, {})
        L.append(f"- {version} ({A if version == 'A' else B}): {s.get('sameness', 'n/a')}"
                 f" — {s.get('reasons', '')}")

    if checks:
        fails = {"A": defaultdict(int), "B": defaultdict(int)}
        pages = {"A": 0, "B": 0}
        for path, res in checks.items():
            v = path.split("/")[1]
            pages[v] += 1
            for r in failed(res):
                fails[v][r] += 1
        L += ["", f"## Rule checks (pages breaking each rule; A has {pages['A']} pages, "
              f"B has {pages['B']})", "", "| Rule | A | B |", "| --- | --- | --- |"]
        for k, label, _ in RULES:
            if fails["A"][k] or fails["B"][k]:
                L.append(f"| {label} | {fails['A'][k]} | {fails['B'][k]} |")
        L.append(f"| **Total rule failures** | **{sum(fails['A'].values())}** | "
                 f"**{sum(fails['B'].values())}** |")

    L += ["", "## Judge's reasons (unblinded)", ""]
    for c in ans.get("comparisons", []):
        k = key["comparisons"].get(c.get("id"))
        if not k:
            continue
        txt = c.get("reasons", "").replace("Left", f"Left[{k['left']}]").replace("Right", f"Right[{k['right']}]")
        L.append(f"- **{c['id']}** {k['brief']} run {k['run']} (left = {k['left']}): {txt}")

    # per change: the judge's extra questions and the measured signals
    chg_path = run / "changes.json"
    if chg_path.exists():
        chg = json.loads(chg_path.read_text())
        ex = defaultdict(lambda: {"A": 0, "B": 0, "tie": 0})
        for c in ans.get("comparisons", []):
            k = key["comparisons"].get(c.get("id"))
            if not k:
                continue
            for q, v in (c.get("extra") or {}).items():
                v = str(v).lower()
                ex[q][k[v] if v in ("left", "right") else "tie"] += 1
        L += ["", "## Per change: judge's extra questions (blind)", "",
              "| Change | Question | B (after) wins | A (before) wins | Tie |",
              "| --- | --- | --- | --- | --- |"]
        for q in chg.get("questions", []):
            v = ex[q["key"]]
            L.append(f"| {', '.join(q['changes'])} | {q['text'].split(':')[0]} | {v['B']} | {v['A']} | {v['tie']} |")
        if checks and chg.get("metrics"):
            tot = {"A": defaultdict(float), "B": defaultdict(float)}
            for path, res in checks.items():
                v = path.split("/")[1]
                for m in chg["metrics"]:
                    tot[v][m["metric"]] += float(res.get(m["metric"]) or 0)
            L += ["", "## Per change: measured in the code (totals across pages)", "",
                  "| Change | Measure | Better if | A (before) | B (after) |",
                  "| --- | --- | --- | --- | --- |"]
            for m in chg["metrics"]:
                L.append(f"| {', '.join(m['changes'])} | {m['label']} | {m['better']} | "
                         f"{tot['A'][m['metric']]:g} | {tot['B'][m['metric']]:g} |")
        if chg.get("not_judged"):
            L += ["", "Not visible in screenshots:"]
            L += [f"- {k}: {v}" for k, v in chg["not_judged"].items()]

    summary = "\n".join(L) + "\n"
    (run / "summary.md").write_text(summary)

    notes = ""
    if A != "none" and B != "none":
        def ref(v):
            for c in (v, f"versions/{v}", f"origin/versions/{v}", f"origin/{v}"):
                if subprocess.run(["git", "-C", str(ROOT), "rev-parse", "-q", "--verify", c],
                                  capture_output=True).returncode == 0:
                    return c
            return v
        r = subprocess.run(["git", "-C", str(ROOT), "log", "--format=- %s%n%b", f"{ref(A)}..{ref(B)}"],
                           capture_output=True, text=True)
        notes = r.stdout.strip()
    decision = (ROOT / "eval" / "prompts" / "DECISION_PROMPT.md").read_text()
    decision += "\n\n---\n\n## 1. What changed between A and B\n\n"
    decision += (notes or "(no change notes; describe the change here)") + "\n"
    if A != "none" and B != "none":
        decision += f"\nCHANGELOG entries and the full diff: `git diff {A} {B}` in the repo.\n"
    decision += "\n## 2 and 3. Results\n\n" + summary
    (run / "decision_input.md").write_text(decision)
    print(summary)
    print(f"Wrote {run.name}/summary.md and {run.name}/decision_input.md")
    print("Paste decision_input.md into the outside AI for the keep / roll back call.")


if __name__ == "__main__":
    main()
