# Number Guessing Game

A small console-based Python game where the player tries to guess a randomly generated number within a limited number of attempts.

## How to Run

```bash
python game.py
```

## Rules

- The game picks a random number between 1 and 100.
- The player has **7 attempts** per round.
- After each wrong guess, a hint is given (too high / too low).
- Score per round is calculated based on how few attempts were used.
- The player can replay as many rounds as they want.

## Project Structure

```
number_guessing_game/
├── game.py          # Entry point
├── player.py        # Player class (name, stats)
├── game_engine.py   # Round logic, hints, scoring
├── score_tracker.py # Tracks scores across rounds
└── README.md
```

## GIT Usage

This project was version-controlled with Git. Key commands used:

```bash
git init
git add .
git commit -m "Initial commit: project scaffold"

# Feature branch for scoring system
git checkout -b feature/score-tracker
# ... implement score_tracker.py ...
git add score_tracker.py
git commit -m "Add ScoreTracker with total and best score"
git checkout main
git merge feature/score-tracker

# Time travel example
git log --oneline
git checkout <commit-hash>   # inspect older state
git checkout main            # return to latest

# Tag a release
git tag v1.0
```
