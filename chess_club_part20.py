# === Stage 20: Аномальные значения ===
# Project: ChessClub
import statistics
from collections import Counter


def detect_outliers(player_records, threshold=3.0):
    numeric_fields = ['rating', 'age', 'games_played', 'tournaments_won']
    outliers = {}
    for field in numeric_fields:
        values = [record.get(field) for record in player_records if isinstance(record.get(field), (int, float))]
        if len(values) < 3:
            continue
        median = statistics.median(values)
        mean = statistics.mean(values)
        stdev = statistics.stdev(values) if len(values) > 1 else 0
        if stdev == 0:
            continue
        lower_bound = mean - threshold * stdev
        upper_bound = mean + threshold * stdev
        field_outliers = [record for record in player_records
                          if isinstance(record.get(field), (int, float))
                          and (record[field] < lower_bound or record[field] > upper_bound)]
        outliers[field] = field_outliers
    return outliers


def flag_anomalous_players(player_records, field='rating'):
    outliers = detect_outliers(player_records)
    flagged = []
    for record in outliers.get(field, []):
        value = record[field]
        median = statistics.median([r[field] for r in player_records
                                    if isinstance(r.get(field), (int, float))])
        flag = 'too_high' if value > median else 'too_low'
        flagged.append({
            'name': record.get('name'),
            'club': record.get('club'),
            'field': field,
            'value': value,
            'flag': flag,
            'deviation': (value - statistics.mean([r[field] for r in player_records
                                                   if isinstance(r.get(field), (int, float))])) / statistics.stdev([r[field] for r in player_records
                                                                                                          if isinstance(r.get(field), (int, float))])
        })
    return flagged


def detect_duplicate_names(player_records):
    names = [record.get('name') for record in player_records]
    counts = Counter(names)
    return [name for name, count in counts.items() if count > 1]


def detect_inactive_players(player_records, inactivity_days=365):
    from datetime import datetime, date
    inactive = []
    for record in player_records:
        join_str = record.get('joined')
        if not join_str:
            continue
        try:
            join_date = datetime.fromisoformat(str(join_str)).date()
            today = date.today()
            days_since = (today - join_date).days
            if days_since > inactivity_days:
                inactive.append({
                    'name': record.get('name'),
                    'club': record.get('club'),
                    'days_since_join': days_since
                })
        except (ValueError, TypeError):
            continue
    return inactive


if __name__ == '__main__':
    sample_players = [
        {'name': 'Alice', 'rating': 1500, 'club': 'Knights', 'joined': '2022-01-15'},
        {'name': 'Bob', 'rating': 1600, 'club': 'Bishops', 'joined': '2021-05-20'},
        {'name': 'Carol', 'rating': 1550, 'club': 'Knights', 'joined': '2023-03-10'},
        {'name': 'Dave', 'rating': 2800, 'club': 'Rooks', 'joined': '2020-11-01'},
        {'name': 'Eve', 'rating': 1480, 'club': 'Queens', 'joined': '2022-07-04'},
        {'name': 'Frank', 'rating': 1520, 'club': 'Bishops', 'joined': '2021-09-18'},
        {'name': 'Alice', 'rating': 1510, 'club': 'Knights', 'joined': '2022-02-01'},
        {'name': 'Grace', 'rating': 1570, 'club': 'Queens', 'joined': '2019-12-31'},
    ]

    anomalies = detect_outliers(sample_players)
    for field, out in anomalies.items():
        print(f"Аномальные значения поля '{field}':")
        for record in out:
            print(f"  {record['name']}: {record[field]}")

    flagged = flag_anomalous_players(sample_players)
    print("\nФлаговые игроки:")
    for record in flagged:
        print(f"  {record['name']}: {record['field']}={record['value']} ({record['flag']}, z={record['deviation']:.2f})")

    dups = detect_duplicate_names(sample_players)
    print(f"\nПовторы имён: {dups}")

    inactive = detect_inactive_players(sample_players)
    print(f"\nНеактивные игроки: {inactive}")
