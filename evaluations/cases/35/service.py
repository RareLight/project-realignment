_cache = {}


def strip(codes):
    key = frozenset(codes)
    if key not in _cache:
        _cache[key] = ",".join(codes)
    return _cache[key]
