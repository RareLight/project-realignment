from collections import Counter

LANES = {"Cedar": "east", "Elm": "west"}
WEIGHTS = {"east": 80, "west": 20}


def score(rows, trip, adjustment):
    if Counter(lane for _, lane, _, _ in rows) != Counter(LANES.values()):
        raise ValueError("lanes")
    if not 0 <= adjustment <= 10:
        raise ValueError("adjustment")
    if trip == "express" and adjustment not in (0, 5):
        raise ValueError("express")
    return sum(WEIGHTS[lane] for _, lane, done, _ in rows if done) - adjustment


def desk(rows, trip, adjustment):
    return score(rows, trip, adjustment)


def upload(rows, trip, adjustment):
    return score(rows, trip, adjustment)


def export(rows, selected):
    return Counter(zone for depot, _, done, zone in rows if depot in selected and done)
