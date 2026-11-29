# === Stage 12: Постраничный вывод ===
# Project: ChessClub
import math


def page_size_from_request(request):
    raw = request.get("page_size")
    try:
        value = int(raw)
    except (TypeError, ValueError):
        return 20
    if value <= 0:
        return 20
    return value


def total_pages(count, page_size):
    if page_size <= 0:
        return 0
    return math.ceil(count / page_size)


def page_number_from_request(request):
    raw = request.get("page")
    try:
        value = int(raw)
    except (TypeError, ValueError):
        return 1
    if value < 1:
        return 1
    return value


def build_player_list_response(player_repository, request):
    page_size = page_size_from_request(request)
    page_number = page_number_from_request(request)
    total = player_repository.count()
    total_pages = total_pages(total, page_size)
    if page_number > total_pages:
        page_number = max(1, total_pages)
    start = (page_number - 1) * page_size
    end = start + page_size
    players = player_repository.get_all()[start:end]
    return {
        "page": page_number,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "has_next": page_number < total_pages,
        "has_prev": page_number > 1,
        "players": players,
    }


def paginate_players(players, page_size, page_number):
    total = len(players)
    total_pages = total_pages(total, page_size)
    if page_number > total_pages:
        page_number = max(1, total_pages)
    start = (page_number - 1) * page_size
    end = start + page_size
    return {
        "page": page_number,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "has_next": page_number < total_pages,
        "has_prev": page_number > 1,
        "players": players[start:end],
    }
