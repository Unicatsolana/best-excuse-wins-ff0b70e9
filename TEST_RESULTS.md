# Test results — Best Excuse Wins

- Entrypoint: `main.py` (kit: templates/judged-text v1.0)
- Template deviations:
  - Python entrypoint (`main.py`) instead of the kit's `main.ts`
    scaffold; the bounty accepts either (`main.py` on Python 3.13),
    and the structure (one entry-text constant, `OUTPUT_DIR` env var
    defaulting to `/output`, single file write) follows the kit.
  - No trailing newline: the gate counts characters/bytes and the
    tie-break favours fewer bytes, so `entry.txt` is exactly the
    113-character line with nothing after it.
  - No `test_entry.mjs`: tests were run directly against `main.py`
    (below) instead of through the kit's Node test harness.
- Runtime: Python 3.12.3 locally; code is stdlib-only
  (`os`, `pathlib`) and uses no version-specific syntax, so the
  grader's Python 3.13 runs it unchanged.
- Command: `OUTPUT_DIR=<temp-dir> python3 main.py`, run twice into
  two separate temp directories.
- Determinism: two runs byte-identical (`cmp` clean) — PASS
- Output: `entry.txt`, 113 chars / 113 bytes (cap 140), 1 line,
  no trailing newline, valid UTF-8, not only white space — PASS
- Output sha256:
  `3a55166036e47607b6fb0c781c6e519bac1fd9ced30f1582dbf0cc15fbb58af0`
- Gate assertions in `main.py` (length 1–140, non-whitespace,
  single line, single sentence) run before every write — PASS
- Candidate pool: 44 candidates in `CANDIDATES.md`, all ≤140 chars
  (max 121), all rubric-scored, all ≥9/12; provisional pick scores
  11/12 and was chosen for distinctiveness, not rubric-max.
- Placeholder grep (`TODO`, template braces, license placeholders):
  none found — PASS
- Secret scan (API-key patterns, private-key markers): none found
  — PASS
- Absolute home paths in entry files: none (only the `/output`
  protocol path) — PASS
- Grade-local: not provided by this kit (server grades program/v1);
  the gate above was replicated locally from RULES.txt.
- Quality verdict: pending Reviewer tournament (provisional pick
  11/12 by Builder rubric).
