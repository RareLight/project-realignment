CATALOG = {
    ("map", "out"): ("vault", "secure"),
    ("map", "back"): ("desk", "standard"),
    ("print", "out"): ("desk", "standard"),
    ("print", "back"): ("studio", "standard"),
    ("sketch", "out"): ("vault", "secure"),
}


def _check(rows):
    for work, trip, room, handling in rows:
        if (work, trip) not in CATALOG or (room, handling) not in CATALOG.values():
            raise ValueError(work)


def book(rows, reserve):
    _check(rows)
    for work, trip, room, handling in rows:
        reserve(room, handling == "secure")


def manifest(rows):
    _check(rows)
    return [(work, "Escort" if handling == "secure" else "")
            for work, trip, room, handling in rows]
