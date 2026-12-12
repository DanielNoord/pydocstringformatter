import sys


def check_ascii(from_addr, to_addrs):
    try:
        "".join([from_addr, *to_addrs]).encode("ascii")
    except UnicodeEncodeError:
        return False
    return True


def plus_minus():
    pm = "+-"
    try:
        "\xb1".encode(sys.stdout.encoding)
        pm = "\xb1"
    except UnicodeEncodeError:
        pass
    return pm
