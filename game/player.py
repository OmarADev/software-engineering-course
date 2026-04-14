"""
Player module — stores player identity and session stats.
"""


class Player:
    def __init__(self, name: str):
        self.name = name
        self.total_guesses = 0
        self.rounds_played = 0
        self.rounds_won = 0

    def record_guess(self):
        """Increment total guess count."""
        self.total_guesses += 1

    def record_round(self, won: bool):
        """Record outcome of a finished round."""
        self.rounds_played += 1
        if won:
            self.rounds_won += 1

    def average_guesses(self) -> float:
        """Return average guesses per won round."""
        if self.rounds_won == 0:
            return 0.0
        return round(self.total_guesses / self.rounds_won, 2)

    def __str__(self):
        return f"Player({self.name})"
