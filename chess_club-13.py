# === Stage 13: Поиск дубликатов ===
# Project: ChessClub
import re
from difflib import SequenceMatcher


def normalize_name(value):
    if value is None:
        return ""
    text = str(value).strip()
    if not text:
        return ""
    parts = re.split(r"[\s\-_]+", text)
    parts = [part.lower() for part in parts if part]
    return "-".join(parts)


def normalize_rating(value):
    if value is None:
        return ""
    return str(int(float(str(value).replace(",", "").strip())))


def normalize_club(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def normalize_entry(value):
    if value is None:
        return ""
    return str(value).strip()


def signature(player):
    name = normalize_name(player.get("name", player.get("ФИО", "")))
    rating = normalize_rating(player.get("rating", player.get("рейтинг", "")))
    club = normalize_club(player.get("club", player.get("клуб", "")))
    entry = normalize_entry(player.get("joined", player.get("вступление", "")))
    return (name, rating, club, entry)


def similarity(a, b):
    if a == b:
        return 1.0
    return SequenceMatcher(None, a, b).ratio()


def detect_duplicates(players, threshold=0.8):
    results = []
    n = len(players)
    for i in range(n):
        for j in range(i + 1, n):
            a = signature(players[i])
            b = signature(players[j])
            if not a or not b:
                continue
            scores = [similarity(a[k], b[k]) for k in range(len(a))]
            best = max(scores)
            if best >= threshold:
                results.append((i, j, best))
    return results
