# === Stage 19: Скользящее среднее ===
# Project: ChessClub
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным целым числом")
    if not values:
        return []

    result = []
    queue = deque(maxlen=window)
    running_sum = 0.0

    for value in values:
        running_sum += value
        queue.append(value)
        if len(queue) == window:
            result.append(running_sum / window)

    return result


class Player:
    def __init__(self, name, rating, club, join_date):
        self.name = name
        self.rating = rating
        self.club = club
        self.join_date = join_date

    def rating_history(self):
        return [self.rating]

    def moving_rating(self, window):
        return moving_average(self.rating_history(), window)

    def __str__(self):
        return f"Игрок: {self.name}, рейтинг: {self.rating}, клуб: {self.club}"


class Game:
    def __init__(self, player_id, result):
        self.player_id = player_id
        self.result = result


if __name__ == "__main__":
    example_player = Player("Алексей", 1500, "Клуб Шахмат", "2023-01-15")
    print(str(example_player))
    print("Скользящее среднее рейтинга (окно 3):", example_player.moving_rating(3))
