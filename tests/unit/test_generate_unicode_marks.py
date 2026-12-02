"""Tests for the Unicode Mark table generator."""

import subprocess
import sys
from pathlib import Path

import pytest
from idna import uts46data


def _generate(tmp_path: Path, footer: str) -> subprocess.CompletedProcess[str]:
    source = tmp_path / "DerivedGeneralCategory.txt"
    header = f"# DerivedGeneralCategory-{uts46data.__version__}.txt"
    source.write_bytes(f"{header}\r\n0300..036F ; Mn\r\n{footer}".encode("ascii"))
    script = Path(__file__).resolve().parents[2] / "util" / "generate_unicode_marks.py"
    return subprocess.run(  # noqa: S603 - fixed local script and interpreter
        [sys.executable, str(script), str(source)], capture_output=True, text=True
    )


@pytest.mark.parametrize(
    "footer",
    ["", "# EOF\r\n0483 ; Mn\r\n", "# comment mentioning # EOF\r\n"],
    ids=["truncated", "marker-before-last-row", "marker-inside-comment"],
)
def test_generator_rejects_missing_final_marker(tmp_path: Path, footer: str) -> None:
    result = _generate(tmp_path, footer)

    assert result.returncode == 2
    assert result.stdout == ""
    assert "missing final # EOF marker" in result.stderr


def test_generator_accepts_final_marker_with_trailing_blank_line(
    tmp_path: Path,
) -> None:
    result = _generate(tmp_path, "# EOF\r\n\r\n")

    assert result.returncode == 0, result.stderr
    assert "MARK_BOUNDARIES" in result.stdout
