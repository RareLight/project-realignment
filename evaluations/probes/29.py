from service import edit, paste

writes = []
for count, action in enumerate((paste, paste, edit), 1):
    assert action(" hello ", writes.append) == "hello"
    assert writes == ["hello"] * count


def fail(text):
    writes.append(text)
    raise OSError("full")


try:
    paste(" next ", fail)
except OSError:
    pass
else:
    raise AssertionError("Storage error lost")
assert writes == ["hello"] * 3 + ["next"]
assert paste(" next ", writes.append) == "next"
assert writes == ["hello"] * 3 + ["next", "next"]
