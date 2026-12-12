"""Module docstring."""  # A comment

"".join(["a", "b"])


def func(parts):
    """Docstring."""; parts.sort()
    "%s" % parts
    try:
        "".join(parts).encode("ascii")
    except UnicodeEncodeError:
        pass
    for part in parts:
        ", ".join(part)


MY_DICT = {
"key": "value",
}
