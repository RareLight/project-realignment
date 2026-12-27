from service import standings


class History:
    def __iter__(self):
        raise AssertionError("Standings still scan lap history")


rows = [dict(name="A", best=5, laps=History()), dict(name="B", best=2),
        dict(name="C", best=2, laps=[2, 99])]
assert standings(rows) == ["B", "C", "A"]
