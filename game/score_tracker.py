"""
ScoreTracker module — accumulates and displays scores across rounds.
"""

from player import Player


class ScoreTracker:
    def __init__(self):
        # Maps player name -> list of round scores
        self._scores: dict[str, list[int]] = {}

    def add_score(self, player_name: str, score: int):
        if player_name not in self._scores:
            self._scores[player_name] = []
        self._scores[player_name].append(score)

    def total_score(self, player_name: str) -> int:
        return sum(self._scores.get(player_name, []))

    def best_score(self, player_name: str) -> int:
        scores = self._scores.get(player_name, [])
        return max(scores) if scores else 0

    def display_summary(self, player: Player):
        print("\n" + "=" * 40)
        print("           GAME SUMMARY")
        print("=" * 40)
        print(f"Player       : {player.name}")
        print(f"Rounds played: {player.rounds_played}")
        print(f"Rounds won   : {player.rounds_won}")
        print(f"Total guesses: {player.total_guesses}")
        print(f"Avg guesses  : {player.average_guesses()} (won rounds)")
        print(f"Total score  : {self.total_score(player.name)} pts")
        print(f"Best round   : {self.best_score(player.name)} pts")
        print("=" * 40)
