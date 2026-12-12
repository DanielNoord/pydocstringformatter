import functools


@functools.lru_cache(maxsize=None)
def is_rst_title(summary: str) -> bool:
    """Check if the second or last line of a summary is one recurring character."""
    lines = summary.splitlines()
    # If the second line is one recurring character we're dealing with a rst title.
    # The last line is checked too, for titles with an overline.
    return any(_is_one_recurring_character(line) for line in lines[1:2] + lines[-1:])


def _is_one_recurring_character(line: str) -> bool:
    """Check if a line, apart from its indentation, is one recurring character."""
    if not (line := line.lstrip()):
        return False
    return line.count(line[0]) == len(line)
