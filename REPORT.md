# Report — Source Credibility Scorer

Date: 2026-12-30
Author: Prat (GitHub: pratvyr)
Batch: A4 AI agent — research/data agents

## What was built

Scores sources on domain tier, recency decay, authorship and citations; flags sponsored content.

Core logic lives in `source_credibility_scorer.py` with a thin CLI in `main.py`. Sample input is
in `sample_sources.json`.

## Design choices

- Standard library only; runs fully offline.
- Mock corpus/LLM behaviour by default — no API keys, no network calls.
- Approval gate before any outward action (alert/publish) where applicable.
- Audit entries are included in the output of every run.

## Verification

- Demo: `python3 main.py --demo` exited 0; output captured verbatim in README.
- Tests: `python3 -m unittest discover -s tests -v` — 7 tests, result: PASS.

## Limitations

Heuristics are intentionally transparent rather than ML-based; swapping the
mock data for a real corpus/API is the natural next step.
