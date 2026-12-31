# === Stage 25: Сравнение периодов ===
# Project: ChessClub
from dataclasses import dataclass
from datetime import date, datetime
from statistics import mean, median


@dataclass(frozen=True)
class PeriodKey:
    name: str
    start: date
    end: date


@dataclass
class Metric:
    label: str
    value: float


def _to_date(value) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    raise TypeError(f"Неверный тип даты: {type(value)!r}")


def _clamp(value: float, low: float, high: float) -> float:
    if value < low:
        return low
    if value > high:
        return high
    return value


def compare_periods(periods, metrics, target=None):
    """Сравнивает несколько периодов по заданным метрикам.

    periods - список PeriodKey.
    metrics - список Metric.
    target - необязательная метрика, к которой нормализуют значения.
    """
    if not periods:
        raise ValueError("Периоды не могут быть пустыми")

    results = []
    for period in periods:
        row = {"period": period.name, "start": period.start, "end": period.end}
        for metric in metrics:
            value = metric.value
            if target is not None:
                if target.label == metric.label:
                    value = _clamp(value, target.value * 0.5, target.value * 2.0)
            row[metric.label] = round(value, 2)
        results.append(row)

    return results


def rank_periods(periods, metrics, metric_label=None):
    """Ранжирует периоды по одной метрике (по умолчанию - первая)."""
    if metric_label is None:
        metric_label = metrics[0].label

    rows = compare_periods(periods, metrics)
    ordered = sorted(
        rows,
        key=lambda r: r.get(metric_label, float("-inf")),
        reverse=True,
    )
    return ordered


def period_summary(periods, metrics, metric_label=None):
    """Вычисляет сводные показатели по всем периодам."""
    if metric_label is None:
        metric_label = metrics[0].label

    rows = compare_periods(periods, metrics)
    values = [row.get(metric_label) for row in rows if row.get(metric_label) is not None]

    summary = {
        "metric": metric_label,
        "count": len(values),
        "mean": round(mean(values), 2) if values else None,
        "median": round(median(values), 2) if values else None,
        "min": round(min(values), 2) if values else None,
        "max": round(max(values), 2) if values else None,
    }
    return summary
