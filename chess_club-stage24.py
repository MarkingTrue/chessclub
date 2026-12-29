# === Stage 24: Рейтинг Эло ===
# Project: ChessClub
def calculate_elo_rating(player1_rating, player2_rating, actual_result, k=32):
    """
    Пересчёт рейтинга Эло после партии.

    Args:
        player1_rating: текущий рейтинг первого игрока.
        player2_rating: текущий рейтинг второго игрока.
        actual_result: результат партии для первого игрока:
            1.0 - победа, 0.5 - ничья, 0.0 - поражение.
        k: коэффициент изменения рейтинга (по умолчанию 32).

    Returns:
        словарь с обновлёнными рейтингами обоих игроков.
    """
    expected1 = 1 / (1 + 10 ** ((player2_rating - player1_rating) / 400))
    expected2 = 1 - expected1

    new_rating1 = player1_rating + k * (actual_result - expected1)
    new_rating2 = player2_rating + k * ((1 - actual_result) - expected2)

    return {
        "player1_rating": round(new_rating1, 2),
        "player2_rating": round(new_rating2, 2),
    }


def update_player_ratings(player1_rating, player2_rating, actual_result, k=32):
    """
    Обновляет рейтинги двух игроков после партии и возвращает обновлённые
    значения рейтингов.

    Args:
        player1_rating: текущий рейтинг первого игрока.
        player2_rating: текущий рейтинг второго игрока.
        actual_result: результат партии для первого игрока (1.0, 0.5, 0.0).
        k: коэффициент изменения рейтинга.

    Returns:
        кортеж (новый_рейтинг_игрока_1, новый_рейтинг_игрока_2).
    """
    result = calculate_elo_rating(player1_rating, player2_rating, actual_result, k)
    return result["player1_rating"], result["player2_rating"]


if __name__ == "__main__":
    rating_a = 1500
    rating_b = 1600

    print("До партии:")
    print(f"Игрок A: {rating_a}")
    print(f"Игрок B: {rating_b}")

    print("\nСценарий 1: Игрок A выигрывает (неожиданно)")
    new_a, new_b = update_player_ratings(rating_a, rating_b, 1.0)
    print(f"Игрок A: {new_a}")
    print(f"Игрок B: {new_b}")

    print("\nСценарий 2: Игрок A проигрывает (неожиданно)")
    new_a, new_b = update_player_ratings(rating_a, rating_b, 0.0)
    print(f"Игрок A: {new_a}")
    print(f"Игрок B: {new_b}")

    print("\nСценарий 3: Игрок A играет на ничью")
    new_a, new_b = update_player_ratings(rating_a, rating_b, 0.5)
