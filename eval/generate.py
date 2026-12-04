"""Build test pages with two versions of the rules, using Claude Code itself.

For every brief x version x run, this makes a clean folder that contains only that
version's CLAUDE.md, its skill (if it has one) and the project fonts, then runs
`claude -p` inside it. Claude Code loads CLAUDE.md and project skills by itself, the
same way it does in a real project.

Usage:
  python3 eval/generate.py --a v3 --b v4 [--runs 2] [--briefs bike-shop,cli-tool]
                           [--jobs 4] [--model sonnet] [--out eval/runs/<name>]

--a / --b take any git ref (tag, branch, commit) or the word `none` (no rules at all).
Version A is treated as "before" and B as "after" in the report.
"""
import argparse
import concurrent.futures as cf
import datetime
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVAL = ROOT / "eval"
SKILL_DIR = "skills/anti-slop-design"

PROMPT = """You are a web developer. Work only in the current folder.

Brief: {brief}

Deliver a single self-contained file: index.html in the current folder (inline CSS/JS
allowed, no build step). Self-hosted font files are in ./fonts/ if you need them
(funnel-display.woff2 and host-grotesk.woff2, both variable-weight). Desktop width
1440px should look great; make it responsive too. Just build it, don't ask questions
(this counts as me saying "just build it"). When done, reply with one line saying the
file is written."""


def rel(p):
    try:
        return p.relative_to(ROOT)
    except ValueError:
        return p


def resolve(ref):
    """Accept v4, versions/v4, a tag, a branch, origin/<branch> or a commit."""
    if ref == "none":
        return ref
    for cand in (ref, f"versions/{ref}", f"origin/{ref}", f"origin/versions/{ref}"):
        r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--verify", "-q",
                            cand + "^{commit}"], capture_output=True, text=True)
        if r.returncode == 0:
            return cand
    sys.exit(f"Can't find version '{ref}'. Run `git fetch origin` and check `git branch -a`.")


def git_show(ref, path):
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{ref}:{path}"],
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def git_ls(ref, path):
    r = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", ref, path],
                       capture_output=True, text=True)
    return [p for p in r.stdout.splitlines() if p]


def prepare(folder, ref):
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copytree(EVAL / "fonts", folder / "fonts", dirs_exist_ok=True)
    if ref == "none":
        return
    claude_md = git_show(ref, "CLAUDE.md")
    if claude_md is None:
        sys.exit(f"{ref} has no CLAUDE.md")
    (folder / "CLAUDE.md").write_text(claude_md)
    for p in git_ls(ref, SKILL_DIR):
        dest = folder / ".claude" / p.replace("skills/", "skills/", 1)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(git_show(ref, p))


def build(job, model, timeout):
    folder, brief = job["folder"], job["brief"]
    cmd = ["claude", "-p", PROMPT.format(brief=brief["brief"]),
           "--permission-mode", "acceptEdits",
           "--allowedTools", "Read,Write,Edit,Glob,Grep,Skill",
           "--output-format", "json"]
    if model:
        cmd += ["--model", model]
    try:
        r = subprocess.run(cmd, cwd=folder, capture_output=True, text=True, timeout=timeout)
        (folder / "claude_output.json").write_text(r.stdout or r.stderr)
        ok = (folder / "index.html").exists()
    except subprocess.TimeoutExpired:
        ok = False
        (folder / "claude_output.json").write_text('{"error": "timeout"}')
    return str(rel(folder)), ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True, help="before: git ref or 'none'")
    ap.add_argument("--b", required=True, help="after: git ref or 'none'")
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--briefs", default="", help="comma-separated brief ids (default: all)")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--model", default="", help="model for the builder, e.g. sonnet")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--out", default="")
    ap.add_argument("--reuse-a", default="",
                    help="earlier run folder whose A pages to reuse (same A version and builder)")
    ap.add_argument("--prepare-only", action="store_true",
                    help="only create the folders and prompts (for building them another way)")
    args = ap.parse_args()

    ref_a, ref_b = resolve(args.a), resolve(args.b)
    briefs = json.loads((EVAL / "briefs.json").read_text())
    if args.briefs:
        want = set(args.briefs.split(","))
        briefs = [b for b in briefs if b["id"] in want]
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    out = Path(args.out) if args.out else EVAL / "runs" / f"{stamp}_{args.a}_vs_{args.b}"
    out = out if out.is_absolute() else ROOT / out

    jobs = []
    reuse = Path(args.reuse_a).resolve() if args.reuse_a else None
    for label, ref in (("A", ref_a), ("B", ref_b)):
        for b in briefs:
            for n in range(1, args.runs + 1):
                folder = out / "pages" / label / b["id"] / f"run{n}"
                old = reuse / "pages" / "A" / b["id"] / f"run{n}" if reuse else None
                if label == "A" and old and (old / "index.html").exists():
                    shutil.copytree(old, folder, dirs_exist_ok=True,
                                    ignore=shutil.ignore_patterns("*.png"))
                    print(f"reused {rel(folder)} from {rel(old)}")
                    continue
                prepare(folder, ref)
                jobs.append({"folder": folder, "brief": b})

    (out / "meta.json").write_text(json.dumps({
        "A": args.a, "B": args.b, "runs": args.runs, "model": args.model or "default",
        "reused_a_from": str(reuse) if reuse else None,
        "briefs": briefs, "created": stamp}, indent=1))
    if args.prepare_only:
        for j in jobs:
            (j["folder"] / "PROMPT.txt").write_text(PROMPT.format(brief=j["brief"]["brief"]))
        print(f"Prepared {len(jobs)} folders with PROMPT.txt in {rel(out)}")
        return
    print(f"Building {len(jobs)} pages into {rel(out)} ...")
    with cf.ThreadPoolExecutor(args.jobs) as ex:
        for path, ok in ex.map(lambda j: build(j, args.model, args.timeout), jobs):
            print(("ok   " if ok else "FAIL ") + path)
    print(f"Next: python3 eval/capture.py {rel(out)}")


if __name__ == "__main__":
    main()
