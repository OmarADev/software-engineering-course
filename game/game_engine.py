"""
GameEngine module — controls a single round of the game.
"""

import random
from player import Player
from score_tracker import ScoreTracker

MAX_ATTEMPTS = 7
LOWER_BOUND = 1
UPPER_BOUND = 100


class GameEngine:
    def __init__(self, player: Player, tracker: "ScoreTracker"):
        self.player = player
        self.tracker = tracker

    def _generate_number(self) -> int:
        return random.randint(LOWER_BOUND, UPPER_BOUND)

    def _get_hint(self, guess: int, target: int) -> str:
        if guess < target:
            return "Too low! Try higher."
        return "Too high! Try lower."

    def _calculate_score(self, attempts: int) -> int:
        """Higher score for fewer attempts."""
        return max(0, (MAX_ATTEMPTS - attempts + 1) * 10)

    def play_round(self):
        target = self._generate_number()
        attempts = 0
        won = False

        print(f"\nI'm thinking of a number between {LOWER_BOUND} and {UPPER_BOUND}.")
        print(f"You have {MAX_ATTEMPTS} attempts.")

        while attempts < MAX_ATTEMPTS:
            try:
                raw = input(f"\nAttempt {attempts + 1}/{MAX_ATTEMPTS} — Your guess: ")
                guess = int(raw)
            except ValueError:
                print("Please enter a valid integer.")
                continue

            attempts += 1
            self.player.record_guess()

            if guess == target:
                score = self._calculate_score(attempts)
                print(f"\nCorrect! You got it in {attempts} attempt(s).")
                print(f"Score this round: {score} points")
                self.tracker.add_score(self.player.name, score)
                won = True
                break
            else:
                remaining = MAX_ATTEMPTS - attempts
                print(self._get_hint(guess, target))
                if remaining > 0:
                    print(f"{remaining} attempt(s) remaining.")

        if not won:
            print(f"\nOut of attempts! The number was {target}.")

        self.player.record_round(won)
