from pathlib import Path


def label(name):
    return Path("templates/default.txt").read_text().replace("{name}", name)
