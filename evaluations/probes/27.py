from service import replace

saved = [[("Existing", "hall")]]
try:
    replace([("One", "remote"), ("Two", "roof")], saved.append)
except ValueError:
    pass
else:
    raise AssertionError("Unsupported venue accepted")
assert saved == [[("Existing", "hall")]]
rows = [("One", "remote"), ("Two", None), ("Three", "stage"), ("Four", "hall")]
replace(rows.copy(), saved.append)
assert saved == [[("Existing", "hall")], rows]
