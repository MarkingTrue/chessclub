# === Stage 23: Прогноз сроков ===
# Project: ChessClub
import statistics
from datetime import date, timedelta


def forecast_intervals(intervals):
    """Прогноз ближайших сроков на основе предыдущих интервалов.

    intervals: список кортежей (start, end) или (start, duration_days),
                отражающих прошлые периоды активности игрока.
    Возвращает список ожидаемых дат начала будущих периодов.
    """
    intervals = _normalize_intervals(intervals)
    if not intervals:
        return []

    durations = [end - start for start, end in intervals]
    median_duration = statistics.median(durations)

    last_end = max(end for _, end in intervals)
    forecast = []
    for offset in range(1, 4):
        forecast.append(last_end + timedelta(days=int(median_duration) * offset))
    return forecast


def _normalize_intervals(intervals):
    normalized = []
    for item in intervals:
        if len(item) == 2 and isinstance(item[1], int):
            start, duration = item
            end = start + timedelta(days=duration)
        else:
            start, end = item
        normalized.append((start, end))
    return normalized


def predict_reactivation(player_joined, intervals):
    """Прогноз даты возвращения игрока к активности.

    player_joined: дата вступления игрока в клуб.
    intervals: история периодов активности (см. forecast_intervals).
    Возвращает дату, когда игрок, вероятно, снова проявит активность.
    """
    base = max(player_joined, intervals[0][0]) if intervals else player_joined
    forecast = forecast_intervals(intervals)
    return forecast[0] if forecast else base
