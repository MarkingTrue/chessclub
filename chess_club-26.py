# === Stage 26: Календарная сетка ===
# Project: ChessClub
def render_calendar(parties, year, month):
    names = set()
    for p in parties:
        if p["year"] == year and p["month"] == month:
            names.add(p["name"])
    days_in_month = 31 if month in (1, 3, 5, 7, 8, 10, 12) else 30
    if month == 2:
        is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
        days_in_month = 29 if is_leap else 28
    first_weekday = _weekday(year, month, 1)
    grid = [[""] * 7 for _ in range(6)]
    for i in range(first_weekday):
        grid[0][i] = _DAY_NAMES[i]
    day = 1
    for week in range(6):
        for col in range(7):
            if day > days_in_month:
                break
            grid[week][col] = str(day)
            day += 1
        if day > days_in_month:
            break
    for week in range(1, 6):
        for col in range(7):
            cell = grid[week][col]
            if cell.isdigit():
                num = int(cell)
                for name in names:
                    if (year, month, num) in parties and parties[(year, month, num)]["name"] == name:
                        grid[week][col] = f"{cell} {name}"
    return "\n".join("  ".join(row).strip() for row in grid)


def _weekday(year, month, day):
    import datetime
    return datetime.date(year, month, day).weekday()


_DAY_NAMES = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
