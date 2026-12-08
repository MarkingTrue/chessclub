# === Stage 16: Статусы записей ===
# Project: ChessClub
import datetime


class PlayerStatus:
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    RETIRED = "retired"

    ALL_STATUSES = [
        PlayerStatus.ACTIVE,
        PlayerStatus.INACTIVE,
        PlayerStatus.SUSPENDED,
        PlayerStatus.RETIRED,
    ]


class Player:
    def __init__(self, name, rating, club, join_date):
        self.name = name
        self.rating = rating
        self.club = club
        self.join_date = join_date
        self.status = PlayerStatus.ACTIVE

    def can_transition_to(self, new_status):
        transition_map = {
            PlayerStatus.ACTIVE: [
                PlayerStatus.INACTIVE,
                PlayerStatus.SUSPENDED,
                PlayerStatus.RETIRED,
            ],
            PlayerStatus.INACTIVE: [
                PlayerStatus.ACTIVE,
                PlayerStatus.RETIRED,
            ],
            PlayerStatus.SUSPENDED: [
                PlayerStatus.ACTIVE,
                PlayerStatus.RETIRED,
            ],
            PlayerStatus.RETIRED: [],
        }
        return new_status in transition_map.get(self.status, [])

    def set_status(self, new_status):
        if new_status not in PlayerStatus.ALL_STATUSES:
            raise ValueError(f"Недопустимый статус: {new_status}")
        if not self.can_transition_to(new_status):
            raise ValueError(
                f"Нельзя перейти из статуса {self.status} в {new_status}"
            )
        self.status = new_status

    def __repr__(self):
        return (
            f"Player(name={self.name!r}, rating={self.rating}, "
            f"club={self.club!r}, join_date={self.join_date!r}, "
            f"status={self.status!r})"
        )


def get_valid_transitions(player):
    transition_map = {
        PlayerStatus.ACTIVE: [
            PlayerStatus.INACTIVE,
            PlayerStatus.SUSPENDED,
            PlayerStatus.RETIRED,
        ],
        PlayerStatus.INACTIVE: [
            PlayerStatus.ACTIVE,
            PlayerStatus.RETIRED,
        ],
        PlayerStatus.SUSPENDED: [
            PlayerStatus.ACTIVE,
            PlayerStatus.RETIRED,
        ],
        PlayerStatus.RETIRED: [],
    }
    return transition_map.get(player.status, [])


if __name__ == "__main__":
    player = Player("Alice", 1500, "Клуб А", datetime.date(2023, 1, 15))
    print(player)
    print("Допустимые переходы:", get_valid_transitions(player))
    player.set_status(PlayerStatus.SUSPENDED)
    print(player)
    print("Допустимые переходы:", get_valid_transitions(player))
    try:
        player.set_status(PlayerStatus.ACTIVE)
    except ValueError as e:
        print("Ошибка:", e)
