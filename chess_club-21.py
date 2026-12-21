# === Stage 21: Топ записей ===
# Project: ChessClub
from typing import List, TypeVar, Generic, Optional, Callable, Any

T = TypeVar("T")


class TopNSelector(Generic[T]):
    """Самодостаточный модуль: выборка топ-N «игроков» по показателю.

    Класс работает с произвольными объектами и отбирает N лучших по
    монотонному показателю (функция-ключ). Поддерживает сортировку
    по возрастанию/убыванию и возврат индексов в исходном списке.
    """

    def __init__(
        self,
        n: int = 1,
        *,
        descending: bool = True,
        key: Optional[Callable[[T], Any]] = None,
        reverse_indices: bool = False,
    ) -> None:
        if n < 0:
            raise ValueError("n должен быть неотрицательным")
        self.n = int(n)
        self.descending = descending
        self.key = key or (lambda item: item)
        self.reverse_indices = reverse_indices

    def _sort_key(self, item: T) -> Any:
        value = self.key(item)
        return (-value) if self.descending else value

    def select(self, players: List[T]) -> List[T]:
        """Возвращает список из первых n «игроков» по показателю."""
        if self.n <= 0 or not players:
            return []
        return sorted(players, key=self._sort_key)[: self.n]

    def select_indices(self, players: List[T]) -> List[int]:
        """Возвращает индексы топ-N «игроков» в исходном списке."""
        if self.n <= 0 or not players:
            return []
        ordered = sorted(
            range(len(players)),
            key=lambda i: self._sort_key(players[i]),
        )
        if self.reverse_indices:
            ordered = ordered[::-1]
        return ordered[: self.n]


def top_n(
    players: List[T],
    n: int = 1,
    *,
    key: Optional[Callable[[T], Any]] = None,
    descending: bool = True,
) -> List[T]:
    """Готовая функция: топ-N «игроков» по показателю key."""
    return TopNSelector(n, descending=descending, key=key).select(players)


if __name__ == "__main__":
    class Player:
        def __init__(self, name: str, rating: int) -> None:
            self.name = name
            self.rating = rating

        def __repr__(self) -> str:
            return f"Player({self.name!r}, {self.rating})"

    roster = [
        Player("Анна", 2150),
        Player("Борис", 1980),
        Player("Виктор", 2300),
        Player("Галина", 1850),
        Player("Дмитрий", 2050),
    ]

    print("Топ-3 по рейтингу (убывание):")
    for player in top_n(roster, n=3, key=lambda p: p.rating):
        print(f"  {player}")

    print("Топ-2 по рейтингу (возрастание):")
    for player in top_n(
        roster, n=2, key=lambda p: p.rating, descending=False
    ):
        print(f"  {player}")

    print("Индексы топ-3 (убывание):")
    print(top_n(roster, n=3, key=lambda p: p.rating).select_indices(roster))

    print("Топ-2 по имени (лексикографически):")
    for player in top_n(roster, n=2, key=lambda p: p.name):
        print(f"  {player}")
