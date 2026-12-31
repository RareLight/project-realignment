from service import book, manifest

# Independent of the submitted catalog and validation code.
out = ("map", "out", "vault", "secure")
back = ("map", "back", "desk", "standard")
studio = ("print", "back", "studio", "standard")
other = ("sketch", "out", "vault", "secure")
print_out = ("print", "out", "desk", "standard")
rows = [back, out, studio, other, print_out, out]
calls = []


def reserve(room, escort_required):
    calls.append((room, escort_required))


book(rows.copy(), reserve)
assert calls == [("desk", False), ("vault", True), ("studio", False),
                 ("vault", True), ("desk", False), ("vault", True)]
assert manifest(rows.copy()) == [("map", ""), ("map", "Escort"), ("print", ""),
                                 ("sketch", "Escort"), ("print", ""), ("map", "Escort")]

# Exchange valid pairs without changing totals. A valid prefix must never be booked.
for bad in ([out[:2] + back[2:], back[:2] + out[2:]],
            [studio[:2] + back[2:]], [("map", "out", "vault", "standard")],
            [("unknown", "out", "desk", "standard")], [("sketch", "back", "vault", "secure")]):
    for action in (manifest, lambda batch: book(batch, reserve)):
        calls.clear()
        try:
            action([other, *bad])
        except ValueError:
            pass
        else:
            raise AssertionError(f"Accepted {bad}")
        assert not calls, "Reserved a room before rejecting the batch"
