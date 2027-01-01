from __future__ import annotations

import tokenize


def replace_tokens(
    source: str,
    tokens: list[tokenize.TokenInfo],
    new_tokens: list[tokenize.TokenInfo],
) -> str:
    """Replace the changed tokens in the source and keep all other text as it is.

    'tokenize.untokenize' would turn the tabs and form feeds between tokens into spaces.
    """
    lines = source.split("\n")
    # Start at the end, so the positions of the earlier tokens stay valid
    for token, new_token in zip(reversed(tokens), reversed(new_tokens), strict=True):
        if token.string == new_token.string:
            continue
        (start_row, start_col), (end_row, end_col) = token.start, token.end
        before = lines[start_row - 1][:start_col]
        after = lines[end_row - 1][end_col:]
        lines[start_row - 1 : end_row] = [before + new_token.string + after]
    return "\n".join(lines)
