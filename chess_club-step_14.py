# === Stage 14: Слияние записей ===
# Project: ChessClub
from datetime import date


def merge_players(player_a, player_b, winner=None):
    winner_name = None
    if winner == "a":
        winner_name = player_a["name"]
    elif winner == "b":
        winner_name = player_b["name"]
    else:
        raise ValueError("Нужно указать 'a' или 'b' как победителя")

    result = {
        "name": winner_name,
        "rating": 0,
        "club": "",
        "joined": None,
        "a_name": player_a["name"],
        "a_rating": player_a["rating"],
        "a_club": player_a["club"],
        "a_joined": player_a["joined"],
        "b_name": player_b["name"],
        "b_rating": player_b["rating"],
        "b_club": player_b["club"],
        "b_joined": player_b["joined"],
    }

    if winner == "a":
        result["rating"] = player_a["rating"] + player_b["rating"]
    else:
        result["rating"] = player_a["rating"] + player_b["rating"]

    result["club"] = player_a["club"] or player_b["club"]
    result["joined"] = player_a["joined"] or player_b["joined"]

    return result


if __name__ == "__main__":
    p1 = {
        "name": "Алексей",
        "rating": 1500,
        "club": "Клуб А",
        "joined": date(2020, 1, 15),
    }
    p2 = {
        "name": "Мария",
        "rating": 1650,
        "club": "Клуб Б",
        "joined": date(2019, 6, 3),
    }

    merged = merge_players(p1, p2, winner="a")
    print(merged)
