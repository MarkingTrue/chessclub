# === Stage 17: Общая сводка ===
# Project: ChessClub
import statistics

from dataclasses import dataclass, field
from statistics import mode
from typing import Dict, List, Optional

@dataclass
class PlayerSummary:
    club: str
    rating: int
    member_since: str

    def to_dict(self) -> Dict[str, str]:
        return {
            "club": self.club,
            "rating": str(self.rating),
            "member_since": self.member_since,
        }


@dataclass
class RatingDistribution:
    rating: int
    count: int

    def to_dict(self) -> Dict[str, int]:
        return {"rating": self.rating, "count": self.count}


def build_rating_buckets(players: List[PlayerSummary]) -> List[RatingDistribution]:
    buckets = {}
    for player in players:
        bucket = min(2000, max(1000, player.rating // 100) * 100)
        buckets[bucket] = buckets.get(bucket, 0) + 1
    return [RatingDistribution(rating=bucket, count=count) for bucket, count in sorted(buckets.items())]


def find_top_rated(players: List[PlayerSummary]) -> Optional[PlayerSummary]:
    if not players:
        return None
    return max(players, key=lambda p: p.rating)


def find_average_rating(players: List[PlayerSummary]) -> float:
    if not players:
        return 0.0
    return statistics.mean([p.rating for p in players])


def summarize_players(players: List[PlayerSummary]) -> Dict[str, object]:
    return {
        "total_players": len(players),
        "average_rating": find_average_rating(players),
        "top_rated": find_top_rated(players).to_dict() if players else None,
        "rating_distribution": [b.to_dict() for b in build_rating_buckets(players)],
    }
