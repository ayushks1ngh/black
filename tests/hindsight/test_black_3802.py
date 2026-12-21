import black

SOURCE = '''\
class A:
    def __str__(self):
        return "foo bar baz qux"  # pyright: ignore[reportGeneralTypeIssues] -- This is some special Django magic that we can't easily tell Pyright about
'''


def test_pragma_comment_stays_on_string_line_in_preview() -> None:
    # A pragma comment (pyright: ignore / type: ignore) must remain on the same
    # line as the expression it applies to; wrapping the returned string in
    # parentheses and moving the comment onto the "return (" line makes it
    # impossible to suppress the type error.
    mode = black.Mode(
        preview=True, enabled_features={black.mode.Preview.string_processing}
    )
    result = black.format_str(SOURCE, mode=mode)
    comment_lines = [line for line in result.splitlines() if "# pyright:" in line]
    assert len(comment_lines) == 1, result
    assert '"foo bar baz qux"' in comment_lines[0], result
