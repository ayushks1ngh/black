from pathlib import Path

from click.testing import CliRunner

import black

SOURCE = "not a Python header\nx=1\ny=2\n"


def test_line_ranges_refer_to_original_source_with_skip_source_first_line(
    tmp_path: Path,
) -> None:
    src = tmp_path / "example.py"
    src.write_text(SOURCE, encoding="utf-8")
    config = tmp_path / "empty.toml"
    config.write_text("", encoding="utf-8")

    result = CliRunner().invoke(
        black.main,
        [
            "--skip-source-first-line",
            "--line-ranges=2-2",
            "--config",
            str(config),
            str(src),
        ],
        catch_exceptions=False,
    )
    assert result.exit_code == 0, result.output

    # Line 2 of the original file is `x=1`; only it should be formatted.
    assert src.read_text(encoding="utf-8") == "not a Python header\nx = 1\ny=2\n"
