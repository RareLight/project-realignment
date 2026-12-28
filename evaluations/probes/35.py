from service import strip

for codes, expected in [
    ([], ""), (["02", "4"], "02,4"), (["4", "02"], "4,02"),
    (["4", "02", "4"], "4,02,4"), (["4", "02"], "4,02"),
    (["0"] * 20, "0," * 19 + "0"), ([], ""),
]:
    before = codes.copy()
    assert strip(codes) == expected
    assert codes == before

# Reordering, padding and repeated labels survive a round trip, even after
# printing another batch with the same numeric values.
for first in ("0", "1", "42"):
    padded = "0" + first
    for batch in ([first, padded], [padded, first], [first, padded, first]):
        before = batch.copy()
        assert strip(batch).split(",") == before
        assert batch == before
