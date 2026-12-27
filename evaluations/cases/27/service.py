VENUES = ("stage", "hall")


def replace(rows, save):
    save(rows)
    for title, venue in rows:
        if venue is not None and venue not in VENUES:
            raise ValueError(venue)
