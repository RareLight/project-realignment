from service import preview, price

for cents in (0, 490, None):
    original = dict(zone="A", grams=250, label="Desk", cents=cents)
    for edits, expected in [({}, cents), (dict(label="Roof", grams=250), cents),
                            (dict(zone="B"), None), (dict(grams=251), None),
                            (dict(zone="B", label="Door", grams=250), None)]:
        parcel = original.copy()
        result = preview(parcel, **edits)
        assert result is not parcel and parcel == original
        assert result == {**original, **edits, "cents": expected}
        assert price(result) == expected and price(parcel) == cents
