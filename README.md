# Software Engineering Course — Omar Abdelaziz
**SRH Berlin University of Applied Sciences**

Pet project: **Console Number Guessing Game** (Python)
A simple game where the player guesses a randomly generated number within limited attempts.
Code lives in [`/game`](./game).

---

## Task Progress

| # | Task | Folder | Status |
|---|------|--------|--------|
| 1 | GIT — basic commands, branching, time-travel | [task-01-git](./task-01-git) | ⬜ Todo |
| 2 | UML — Use-Case, Class, Activity, Component diagrams | [task-02-uml](./task-02-uml) | ⬜ Todo |
| 3 | Requirements — Airtable/Notion + professional tool | [task-03-requirements](./task-03-requirements) | ⬜ Todo |
| 4 | Analysis — checklist + 2-page analysis | [task-04-analysis](./task-04-analysis) | ⬜ Todo |
| 5 | DDD — Event Storming, Core Domain Chart, mappings | [task-05-ddd](./task-05-ddd) | ⬜ Todo |
| 6 | Metrics — SonarQube or equivalent, screenshots | [task-06-metrics](./task-06-metrics) | ⬜ Todo |
| 7 | Clean Code — 5 examples in code + personal cheat sheet | [task-07-clean-code](./task-07-clean-code) | ⬜ Todo |
| 8 | Refactoring — 2 non-trivial examples, before/after | [task-08-refactoring](./task-08-refactoring) | ⬜ Todo |
| 9 | Build Management — Makefile / Gradle / etc. | [task-09-build](./task-09-build) | ⬜ Todo |
| 10 | CI/CD — GitHub Actions pipeline (3+ steps) | [task-10-ci-cd](./task-10-ci-cd) | ⬜ Todo |
| 11 | Unit Tests — integrated into build | [task-11-unit-tests](./task-11-unit-tests) | ⬜ Todo |
| 12 | IDE — favourite shortcuts, setup notes | [task-12-ide](./task-12-ide) | ⬜ Todo |
| 13 | AI Coding — setup + personal experience log | [task-13-ai-coding](./task-13-ai-coding) | ⬜ Todo |
| 14 | Functional Programming — FP concepts demonstrated | [task-14-functional-programming](./task-14-functional-programming) | ⬜ Todo |

> Status: ⬜ Todo · 🔄 In Progress · ✅ Done

---

## Repo Structure

```
software-engineering-course/
├── game/                        # Pet project — Number Guessing Game (Python)
├── task-01-git/                 # GIT screenshots, branch/merge log
├── task-02-uml/                 # UML diagram exports (PNG/PDF)
├── task-03-requirements/        # Requirements list + tool screenshots
├── task-04-analysis/            # Analysis checklist + written analysis
├── task-05-ddd/                 # Event storming board + domain diagrams
├── task-06-metrics/             # SonarQube output + explanation
├── task-07-clean-code/          # CCD examples + cheat sheet PDF
├── task-08-refactoring/         # Before/after refactoring examples
├── task-09-build/               # Build config (Makefile or similar)
├── task-10-ci-cd/               # GitHub Actions workflow YAML
├── task-11-unit-tests/          # Unit test files
├── task-12-ide/                 # IDE setup notes + shortcuts
├── task-13-ai-coding/           # AI tool setup + experience log
└── task-14-functional-programming/  # FP demonstrations
```

---

## Pet Project — Number Guessing Game

**Language:** Python 3  
**Run:** `python game/game.py`

The player enters their name, then tries to guess a number between 1–100 in 7 attempts.
After each guess, a hint is given. Score is calculated based on how few attempts were used.
Results are tracked across multiple rounds in one session.

**Modules:**
- `game.py` — entry point
- `player.py` — Player class (name, stats)
- `game_engine.py` — round logic, hints, scoring
- `score_tracker.py` — session score accumulation and summary

---

## GIT Quick Reference (Task 1)

```bash
# Basic flow
git init
git add .
git commit -m "message"
git log --oneline

# Branching
git checkout -b feature/score-tracker
git merge feature/score-tracker

# Time travel
git checkout <commit-hash>   # inspect old state
git checkout main            # return to latest

# Tags
git tag v1.0
git push origin --tags
```

Full documentation with screenshots → [`task-01-git/`](./task-01-git)
