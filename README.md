# design-rules

Rules and a design guide that stop Claude from building websites that look AI-made,
plus a test kit to check whether each new version is actually better.

| File | What it is | Loaded |
| --- | --- | --- |
| `CLAUDE.md` | The hard rules: fonts, banned looks, the 4px grid, the final checklist | Every Claude Code session in the project |
| `skills/anti-slop-design/SKILL.md` | The design guide: direction, layouts, hero options, the 22 backgrounds, component libraries, motion values | Only when Claude is designing or fixing UI |
| `CHANGELOG.md` | What changed in each version and why | |
| `REELS.md` | Every reel the rules are built from, and what was taken from it | |
| `eval/` | The before/after test kit | |
| `eval/RESULTS.md` | The outside judge's verdict for each tested version | |

Each version is a branch, `versions/v2`, `versions/v3`, `versions/v4` and so on, and
`main` is the current version. To compare or roll back:
```bash
git fetch origin
git diff origin/versions/v3 origin/versions/v4
git checkout origin/versions/v3 -- CLAUDE.md skills/
```
The test kit accepts `v4`, `versions/v4` or any git ref.

---

## Use it in a project

1. Copy `CLAUDE.md` into the project root.
2. Install the skill once for all projects:
   ```bash
   mkdir -p ~/.claude/skills && cp -r skills/anti-slop-design ~/.claude/skills/
   ```
   To use it for one project only, copy it to `<project>/.claude/skills/` instead.
3. Put the font files in the project and self-host them. `eval/fonts/` has Funnel
   Display and Host Grotesk.

---

## Add a new reel

1. Send the reel to Claude and ask it to update the rules.
2. Claude decides, point by point, whether each item is a hard rule (`CLAUDE.md`) or
   guidance (the skill). It flags any conflict with existing rules instead of quietly
   overwriting them.
3. Claude updates `CHANGELOG.md` and `REELS.md` and pushes the next version as a new
   branch (for example `versions/v5`).
4. Run the test below. Merge it into `main` only if the outside judge says to keep it.

---

## Test a new version (before vs after)

Claude builds the pages. An outside AI (Gemini, ChatGPT or another) judges them and
makes the keep or roll-back call. Claude never judges its own changes.

### One-time setup
```bash
pip install -r requirements.txt
python3 -m playwright install chromium
```
You also need Claude Code (`claude`) installed and logged in.

### 1. Build the pages (about 15–30 minutes)
```bash
python3 eval/generate.py --a v4 --b v5 --runs 2
```
- This builds every brief in `eval/briefs.json` with both versions, twice each.
- Each build runs `claude -p` in a clean folder that holds only that version's
  `CLAUDE.md` and skill.
- `--briefs bike-shop,cli-tool` limits the briefs; `--model sonnet` picks the builder
  model; `--a none` compares against no rules at all.

### 2. Screenshot and check
```bash
python3 eval/capture.py eval/runs/<run>
```
- Saves a desktop, full-page and phone screenshot of every page.
- Runs the rule checker (`eval/checks.py`): banned fonts, ALL CAPS, middle dots, emoji,
  purple, off-grid spacing, and so on.

### 3. Make the blinded judge packet
```bash
python3 eval/make_packet.py eval/runs/<run>
```
- Creates `eval/runs/<run>/judge/judge_packet.pdf` and `JUDGE_PROMPT.md`.
- Every pair is shown twice with the sides swapped, in shuffled order, as "Left" and
  "Right" only.
- The answer key goes to `eval/runs/<run>/key.json`. **Don't upload the key.**

### 4. Let the outside AI judge
1. Open Gemini or ChatGPT (a model with good image understanding).
2. Upload `judge_packet.pdf` and paste the contents of `JUDGE_PROMPT.md`.
3. Save its JSON reply as `eval/runs/<run>/judge_answers.json`.

### 5. Score
```bash
python3 eval/score.py eval/runs/<run>
```
This unblinds the answers and writes two files:
- `summary.md`: win rates per criterion, swap consistency, sameness, results per
  brief, and the rule checks.
- `decision_input.md`: the decision prompt, the change notes and the summary.

### 6. Let the outside AI decide
1. Paste `decision_input.md` into the same outside AI.
2. It answers **KEEP B**, **ROLL BACK TO A** or **KEEP B WITH CHANGES**, with
   reasons.
3. Record the verdict in `eval/RESULTS.md`.

### Reading the results
- **Swap consistency** is how often the judge picked the same winner both ways round.
  Below about 70% means the judge is guessing, so trust the result less.
- **Small runs are noisy.** With fewer than about 10 pairs, or a win rate between 40%
  and 60%, treat the result as "no clear difference".
- **Check the judge yourself now and then.** Pick winners for a few pairs before
  reading its answers. If it keeps disagreeing with you, change the criteria in
  `eval/prompts/JUDGE_PROMPT.md`.

---

## Credits

Built from unslop by Damir Sokolovsky (CC BY 4.0), Anthropic's frontend-design skill
(Apache 2.0) and the Instagram reels listed in `REELS.md`. Full credits are at the end
of the skill.
