from pathlib import Path

from factory_method import ConsoleLoggerFactory, FileLoggerFactory, UpperFileLoggerFactory, LoggerFactory
from strategy import LoggerConsole, LoggerFile, LoggerFileUpper


def test_console_factory() -> None:
    assert isinstance(ConsoleLoggerFactory().create_strategy(), LoggerConsole)


def test_file_factory(tmp_path: Path) -> None:
    assert isinstance(FileLoggerFactory(tmp_path / "app.log").create_strategy(), LoggerFile)


def test_file_upper_factory(tmp_path: Path) -> None:
    assert isinstance(UpperFileLoggerFactory(tmp_path / "app.log").create_strategy(), LoggerFileUpper)

