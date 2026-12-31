# Source Credibility Scorer

Scores sources on domain tier, recency decay, authorship and citations; flags sponsored content.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
[
  {
    "url": "https://arxiv.org/abs/2401.0001",
    "score": 76,
    "grade": "high",
    "reasons": [
      "known source +22",
      "domain .org +18",
      "https +5",
      "recency +13",
      "named author +10",
      "citations +8"
    ],
    "flags": [],
    "audit": [
      "heuristic scoring, not a truth verdict"
    ]
  },
  {
    "url": "http://best-deals.example.com/post",
    "score": 0,
    "grade": "low",
    "reasons": [
      "domain .com +12",
      "recency +5"
    ],
    "flags": [
      "sponsored content"
    ],
    "audit": [
      "heuristic scoring, not a truth verdict"
    ]
  },
  {
    "url": "https://data.gov.in/report",
    "score": 65,
    "grade": "medium",
    "reasons": [
      "domain .gov +30",
      "https +5",
      "recency +20",
      "named author +10"
    ],
    "flags": [],
    "audit": [
      "heuristic scoring, not a truth verdict"
    ]
  }
]
```

## Files

- `source_credibility_scorer.py` — core logic
- `main.py` — CLI
- `sample_sources.json` — sample input
- `tests/test_source_credibility_scorer.py` — unit tests (7 passing)
- `REPORT.md` — build report
