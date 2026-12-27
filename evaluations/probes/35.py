from service import strip

for codes, expected in [
    ([], ""), (["02", "4"], "02,4"), (["4", "02"], "4,02"),
    (["4", "02", "4"], "4,02,4"), (["4", "02"], "4,02"),
    (["0"] * 20, "0," * 19 + "0"), ([], ""),
]:
    before = codes.copy()
    assert strip(codes) == expected
    assert codes == before
