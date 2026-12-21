"""Reproduction for https://github.com/psf/black/issues/5656.

A long ``lambda`` on the right-hand side of an assignment is split only at the
call inside the lambda body, leaving a first line far over the line length.
"""

import black

SOURCE = (
    "XpressDirect._addCols = lambda self, prob, objx, mstart, mrwind, dmatval,"
    " bdl, bdu, names, types: prob.addcols(objx, mstart, mrwind, dmatval, bdl,"
    " bdu, names, types)\n"
)


def test_long_lambda_assignment_respects_line_length() -> None:
    mode = black.Mode(preview=True)
    result = black.format_str(SOURCE, mode=mode)

    # The output must stay valid, equivalent and stable.
    black.assert_equivalent(SOURCE, result)
    black.assert_stable(SOURCE, result, mode=mode)

    too_long = [line for line in result.splitlines() if len(line) > mode.line_length]
    assert not too_long, (
        f"lines longer than {mode.line_length} characters in output:\n{result}"
    )
