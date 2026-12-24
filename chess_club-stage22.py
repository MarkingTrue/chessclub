# === Stage 22: Текстовая гистограмма ===
# Project: ChessClub
def club_histogram(players, top=10):
    clubs = {}
    for p in players:
        club = p.club
        clubs[club] = clubs.get(club, 0) + 1
    ordered = sorted(clubs.items(), key=lambda kv: (-kv[1], kv[0]))
    ordered = ordered[:top]
    max_count = max(v for _, v in ordered) if ordered else 0
    width = max(len(k) for k, _ in ordered) if ordered else 1
    line = "Клуб" + " " * (width - len("Клуб")) + "|"
    total = sum(v for _, v in ordered)
    print(f"{"Клуб":<{width}} | {'Блоки':>10} | Игроки | Доля")
    print("-" * (len(line) + 11 + 8))
    for club, count in ordered:
        bar = "#" * (int(round((count / max_count) * 30)) if max_count else 0)
        share = (count / total * 100) if total else 0
        print(f"{club:<{width}} | {bar:<30} | {count:<5} | {share:5.1f}%")
    print("-" * (len(line) + 11 + 8))
    print(f"Всего уникальных клубов (показано): {len(ordered)}")
    if not ordered:
        print("Нет данных о клубах.")
    return ordered


class Player:
    def __init__(self, name, rating, club, join_date):
        self.name = name
        self.rating = rating
        self.club = club
        self.join_date = join_date


class Game:
    def __init__(self, player1, player2, result):
        self.player1 = player1
        self.player2 = player2
        self.result = result
