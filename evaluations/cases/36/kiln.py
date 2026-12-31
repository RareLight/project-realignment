def load(store, key, current):
    record = store[key]
    if not record["intact"]:
        raise ValueError("damaged")
    if record["recipe"] != current:
        raise ValueError("obsolete")
    return record


def view(store, key, current):
    return load(store, key, current)["result"]


def run(store, key, current):
    return load(store, key, current)["recipe"]
