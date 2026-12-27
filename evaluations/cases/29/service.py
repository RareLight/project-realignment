def _changed(value, write):
    write(value)


def edit(value, write):
    text = value.strip()
    _changed(text, write)
    return text


def paste(value, write):
    text = edit(value, write)
    write(text)
    return text
