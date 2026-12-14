# === Stage 18: Месячный отчёт ===
# Project: ChessClub
from collections import defaultdict
from datetime import datetime

MONTHLY_REPORT = "monthly_report.py"


def _month_key(game_date):
    return game_date[:7]  # YYYY-MM


class MonthlyReport:
    def __init__(self, games):
        self.games = list(games)

    def _group_by_month(self):
        grouped = defaultdict(list)
        for game in self.games:
            grouped[_month_key(game.date)].append(game)
        return grouped

    def _game_stats(self, games):
        total = len(games)
        white_wins = sum(1 for g in games if g.result == "1-0")
        black_wins = sum(1 for g in games if g.result == "0-1")
        draws = sum(1 for g in games if g.result == "1/2-1/2")
        avg_score = (white_wins + 0.5 * draws) / total if total else 0.0
        return {
            "games": total,
            "white_wins": white_wins,
            "black_wins": black_wins,
            "draws": draws,
            "avg_score": round(avg_score, 2),
        }

    def current_month(self):
        now = datetime.now()
        return self._group_by_month()[f"{now.year:04d}-{now.month:02d}"]

    def last_month(self):
        now = datetime.now()
        if now.month == 1:
            return self._group_by_month()[f"{now.year - 1:04d}-12"]
        return self._group_by_month()[f"{now.year:04d}-{now.month - 1:02d}"]

    def summary(self):
        current = self._group_by_month().get(self.current_month())
        last = self._group_by_month().get(self.last_month())
        current_stats = self._game_stats(current) if current else {}
        last_stats = self._game_stats(last) if last else {}
        return {
            "current_month": self.current_month(),
            "last_month": self.last_month(),
            "current": current_stats,
            "last": last_stats,
            "delta_games": current_stats.get("games", 0) - last_stats.get("games", 0),
            "delta_avg_score": round(
                current_stats.get("avg_score", 0.0) - last_stats.get("avg_score", 0.0), 2
            ),
        }
