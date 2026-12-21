"""Reproduction for https://github.com/psf/black/issues/2893.

A keyword argument whose value does not fit on the line is joined into one
line longer than the line length, instead of wrapping the value in
parentheses (e.g. ``arg=(\n    value\n)``).
"""

import black

SOURCE = """\
func(
    long_long_long_long_long_long_long_long_long_long_long_arg=
    long_long_long_long_long_class.long_long_long_long_attr
    )
"""


def test_long_keyword_argument_value_respects_line_length() -> None:
    mode = black.Mode(preview=True)
    result = black.format_str(SOURCE, mode=mode)

    # Output must stay valid and stable.
    black.assert_equivalent(SOURCE, result)
    assert black.format_str(result, mode=mode) == result

    too_long = [line for line in result.splitlines() if len(line) > mode.line_length]
    assert not too_long, f"lines longer than {mode.line_length}: {too_long!r}"
