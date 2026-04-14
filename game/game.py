"""
Number Guessing Game
A console-based game where the player guesses a randomly generated number.
"""

import random
from player import Player
from game_engine import GameEngine
from score_tracker import ScoreTracker


def main():
    print("=" * 40)
    print("     NUMBER GUESSING GAME")
    print("=" * 40)

    name = input("Enter your name: ").strip() or "Player"
    player = Player(name)
    tracker = ScoreTracker()
    engine = GameEngine(player, tracker)

    while True:
        engine.play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break

    tracker.display_summary(player)
    print("\nThanks for playing. Goodbye!")


if __name__ == "__main__":
    main()
