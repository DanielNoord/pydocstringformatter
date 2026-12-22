import token
import tokenize

PREVIOUS_TOKEN_MARKERS = (token.INDENT, token.ENDMARKER, token.NEWLINE)


def is_docstring(tokens: list[tokenize.TokenInfo], index: int) -> bool:
    """Check if the token at the given index represents a docstring."""
    tokeninfo = tokens[index]
    return (
        tokeninfo.type == token.STRING
        and tokeninfo.line.strip().startswith(("'", '"'))
        and _starts_statement(tokens, index)
        and _ends_statement(tokeninfo)
    )


def _starts_statement(tokens: list[tokenize.TokenInfo], index: int) -> bool:
    """Check that the string is the first token of its statement.

    Lines inside brackets end with the same token as blank lines and comments.
    """
    previous_index = index - 1
    if not tokens[index].start[1]:
        while previous_index >= 0 and tokens[previous_index].type in {
            token.COMMENT,
            token.NL,
        }:
            previous_index -= 1
    return tokens[previous_index].type in PREVIOUS_TOKEN_MARKERS


def _ends_statement(tokeninfo: tokenize.TokenInfo) -> bool:
    """Check that only a comment or a semicolon follows the string on its line.

    Otherwise the string starts an expression, like ``"".join(lines)``.
    """
    last_line = tokeninfo.line.rstrip("\r\n").rsplit("\n", 1)[-1]
    rest = last_line[tokeninfo.end[1] :].strip()
    return not rest or rest.startswith(("#", ";"))
