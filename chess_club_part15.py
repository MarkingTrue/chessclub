# === Stage 15: Избранное ===
# Project: ChessClub
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Player:
    name: str
    rating: int
    club: str
    join_date: date
    is_favorite: bool = False

    def toggle_favorite(self):
        self.is_favorite = not self.is_favorite
        return self.is_favorite

    @property
    def favorites(self):
        return [p for p in Player.all_players().values() if p.is_favorite]


@dataclass
class ChessClub:
    players: dict = field(default_factory=dict)
    id_counter: int = field(default_factory=lambda: id(Player))

    @classmethod
    def all_players(cls):
        return cls.players

    def add_player(self, player):
        self.players[player.name] = player
        return player

    def mark_favorite(self, name):
        player = self.players.get(name)
        if player:
            player.is_favorite = True
            return True
        return False

    def unmark_favorite(self, name):
        player = self.players.get(name)
        if player:
            player.is_favorite = False
            return True
        return False

    def is_favorite(self, name):
        return self.players.get(name).is_favorite if name in self.players else False

    def toggle_favorite(self, name):
        player = self.players.get(name)
        if player:
            player.is_favorite = not player.is_favorite
            return player.is_favorite
        return False

    def favorites(self):
        return list(self.players.values()) if self.players else []


if __name__ == "__main__":
    club = ChessClub()
    club.add_player(Player("Alice", 1500, "White Knights", date(2023, 1, 15)))
    club.add_player(Player("Bob", 1600, "Black Queens", date(2023, 2, 20)))
    club.add_player(Player("Carol", 1450, "White Knights", date(2023, 3, 5)))

    print("Игроки:", club.favorites())
    print("Избранное:", club.favorites())

    club.mark_favorite("Alice")
    print("После отметки:", club.favorites())

    club.toggle_favorite("Alice")
    print("После снятия:", club.favorites())

    print("Alice избран:", club.is_favorite("Alice"))
    print("Bob избран:", club.is_favorite("Bob"))

    club.toggle_favorite("Bob")
    print("После пометки Bob:", club.favorites())
    print("Alice избран:", club.is_favorite("Alice"))
    print("Bob избран:", club.is_favorite("Bob"))
    print("Carol избран:", club.is_favorite("Carol"))
