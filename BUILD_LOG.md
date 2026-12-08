# BUILD_LOG — The Office One-Liner Open

- 8 Des 2026 ~08:35 WIB (worker run, build-only task from the
  `makefun-new-bounty-screen` screening run): bounty opened
  8 Des 2026 01:19 UTC (08:19 WIB), entries close 9 Des 2026
  01:20 UTC (08:20 WIB). Prize $2 total (1st $0.91 / 2nd $0.64 /
  3rd $0.45). Free entry. program/v1 harness; 3 blind rounds,
  next cutoff 8 Des 09:19:51 UTC.
- Kit downloaded fresh from
  `https://make.fun/c/u-anhtan7d123-the-office-one-liner-open-0f603e8f/kit`:
  8.5M tarball; `kit.json` bundle_sha256
  `061a4966ad15687304fddc8be0c3ff0c74087ce334ec15a4b6acd01f17a5e025`
  matches the escrow rules hash in the requirements.
- GitHub repo `Mitselwixel/office-one-liner` created 8 Des 2026,
  after the bounty opened.
- Entry line authored fresh in this session: 8 candidates drafted
  (see NOTES.md), winner picked against the judge's brief —
  the office fridge label sign twisted into "evidence"
  (114 characters, single line, original; no Monday / "per my
  last email" / coffee / circling-back material):
  "The office fridge has a sign that says 'label your food,' so I
  labelled mine 'evidence' — nobody touches evidence."
- `main.py`: stdlib-only, deterministic, self-checks (1-280 chars,
  single line, not only whitespace, no trailing whitespace,
  byte-identical round-trip), writes to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
  chmod 0644 on the file only (never on `/output` itself), and prints
  exactly the joke to stdout, nothing else.
- Local run: `MAKEFUN_OUTPUT_DIR=/tmp/office-one-liner-out python3 main.py`
  passes; stdout exactly the joke, exit 0, output verified 114
  characters, one line, valid UTF-8, mode 0644.
- Files: `main.py`, `README.md`, `BUILD_LOG.md`, `NOTES.md`,
  `LICENSE` (MIT), `.makefun/owner.json` (wallet
  8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K).
- Bundle + submit NOT done by this worker (top-level only).
