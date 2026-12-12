import token
import tokenize

PREVIOUS_TOKEN_MARKERS = (token.INDENT, token.ENDMARKER, token.NEWLINE)


def is_docstring(
    tokeninfo: tokenize.TokenInfo, previous_token: tokenize.TokenInfo
) -> bool:
    """Check if a token represents a docstring."""
    if (
        tokeninfo.type == token.STRING
        and (
            previous_token.type in PREVIOUS_TOKEN_MARKERS
            or previous_token.type == token.NL
            and not tokeninfo.start[1]
        )
        and tokeninfo.line.strip().startswith(("'", '"'))
    ):
        return _ends_statement(tokeninfo)
    return False


def _ends_statement(tokeninfo: tokenize.TokenInfo) -> bool:
    """Check that only a comment or a semicolon follows the string on its line.

    Otherwise the string starts an expression, like ``"".join(lines)``.
    """
    last_line = tokeninfo.line.rstrip("\r\n").rsplit("\n", 1)[-1]
    rest = last_line[tokeninfo.end[1] :].strip()
    return not rest or rest.startswith(("#", ";"))
