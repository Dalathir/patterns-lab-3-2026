from pathlib import Path

import pytest

from strategy import Logger, LogLevel
from strategy import LoggerConsole, LoggerFile, LoggerFileUpper


def test_console_output(capsys: pytest.CaptureFixture[str]) -> None:
    LoggerConsole().log("six-seven")

    assert "six-seven" in capsys.readouterr().out


def test_file_output(tmp_path: Path) -> None:
    path = tmp_path / "app.log"
    LoggerFile(path).log("six-seven")

    assert "six-seven" in path.read_text(encoding="utf-8")


def test_upper_file_output(tmp_path: Path) -> None:
    path = tmp_path / "app.log"
    LoggerFileUpper(path).log("six-seven")

    assert "SIX-SEVEN" in path.read_text(encoding="utf-8")


def test_format_message() -> None:
    text = Logger(LoggerConsole())._format(LogLevel.INFO, "six-seven")

    assert "[INFO] six-seven" in text


def test_log_with_wrong_level_type() -> None:
    logger = Logger(LoggerConsole())

    with pytest.raises(ValueError):
        logger.log("ABOBA", "six-seven")


def test_invalid_level_is_rejected() -> None:
    with pytest.raises(ValueError):
        LogLevel("ABOBA")


