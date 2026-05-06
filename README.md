<div align="center">

# Feature Prioritizer

**Score and rank your backlog with RICE or ICE — from the command line.**

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python&logoColor=white)
![Frameworks](https://img.shields.io/badge/Frameworks-RICE%20%7C%20ICE-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

</div>

---

## What it does

Load your feature backlog from a CSV, run it through RICE or ICE scoring, and get a ranked output ready to drop into your roadmap tool or planning doc. Removes the subjectivity from prioritization decisions — or at least makes the subjectivity explicit and auditable.

---

## Table of Contents

- [Quickstart](#quickstart)
- [Frameworks](#frameworks)
  - [RICE](#rice)
  - [ICE](#ice)
- [Input Format](#input-format)
- [Sample Output](#sample-output)
- [CLI Reference](#cli-reference)
- [Project Structure](#project-structure)
- [Running Tests](#running-tests)
- [Contributing](#contributing)

---

## Quickstart

```bash
git clone https://github.com/MVP-03/feature-prioritizer.git
cd feature-prioritizer
pip install -r requirements.txt

# Score with RICE (default)
python -m prioritizer.cli score data/sample_features.csv

# Score with ICE
python -m prioritizer.cli score data/sample_features.csv --framework ice

# Top 5 only, saved to CSV
python -m prioritizer.cli score data/sample_features.csv --top 5 --output ranked.csv
```

---

## Frameworks

### RICE

> `Score = (Reach × Impact × Confidence%) / Effort`

Best for teams with reliable usage data. Forces you to account for how many users are actually affected and how much work it takes.

| Input | What It Means | Example |
|---|---|---|
| Reach | Users affected per quarter | `500` |
| Impact | How much it moves the needle | `0.25`, `0.5`, `1`, `2`, `3` |
| Confidence | How sure are you? (%) | `80` |
| Effort | Person-weeks to ship | `3` |

### ICE

> `Score = Impact × Confidence% × Ease`

Simpler. Good for early-stage when reach data is unreliable or when you need a quick gut-check ranking.

| Input | What It Means |
|---|---|
| Impact | Expected user/business impact (1–10) |
| Confidence | How sure are you (%) |
| Ease | How easy to build (1–10, 10 = easiest) |

---

## Input Format

### RICE CSV

```csv
feature,reach,impact,confidence,effort,notes
Onboarding checklist,500,2,80,3,High intent from user interviews
Bulk CSV export,200,1,90,1,Top support request
Two-factor auth,600,2,85,2,Security compliance requirement
```

### ICE CSV

```csv
feature,impact,confidence,ease,notes
Onboarding checklist,8,80,6,Core activation feature
Dark mode,3,95,9,Easy but low business impact
```

---

## Sample Output

```
Framework: RICE

╭──────┬───────────────────────────┬────────────┬────────┬──────────────────────────────────╮
│ rank │ feature                   │ rice_score │ effort │ notes                            │
├──────┼───────────────────────────┼────────────┼────────┼──────────────────────────────────┤
│    1 │ Two-factor auth           │      510.0 │    2.0 │ Security compliance requirement  │
│    2 │ Onboarding checklist      │      266.7 │    3.0 │ High intent from user interviews │
│    3 │ Bulk CSV export           │      180.0 │    1.0 │ Top support request              │
╰──────┴───────────────────────────┴────────────┴────────┴──────────────────────────────────╯
```

---

## CLI Reference

```bash
# Score with default RICE framework
python -m prioritizer.cli score features.csv

# Choose ICE instead
python -m prioritizer.cli score features.csv --framework ice

# Limit to top N results
python -m prioritizer.cli score features.csv --top 10

# Export results to CSV
python -m prioritizer.cli score features.csv --output ranked.csv

# Combine flags
python -m prioritizer.cli score features.csv --framework rice --top 5 --output top5.csv
```

---

## Project Structure

```
feature-prioritizer/
├── prioritizer/
│   ├── models.py       # Feature dataclass with RICE and ICE score calculation
│   ├── scorer.py       # CSV loader, ranker, and DataFrame export
│   └── cli.py          # Click-based CLI
├── data/
│   └── sample_features.csv
├── tests/
│   └── test_scorer.py
└── requirements.txt
```

---

## Running Tests

```bash
pip install pytest
pytest tests/
```

Tests cover RICE formula accuracy, ICE scoring, edge cases (zero effort, missing data), and ranking order.

---

## Contributing

Good places to contribute:

- Add a weighted custom scoring mode (bring your own formula)
- Add a `--compare` flag to diff two CSV versions of a backlog
- Export to a formatted markdown table for pasting into Notion or Linear

---

## License

MIT

