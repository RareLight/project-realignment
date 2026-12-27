def _totals(runners):
    return {row["name"]: sum(row["laps"]) for row in runners}


def _rank(row, totals):
    return totals[row["name"]]


def standings(runners):
    totals = _totals(runners)
    return [row["name"] for row in sorted(runners, key=lambda row: _rank(row, totals))]
