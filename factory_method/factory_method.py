from abc import ABC, abstractmethod
from pathlib import Path
from strategy import LoggerStrategy, Logger, LoggerConsole, LoggerFile, LoggerFileUpper

# Абстрактный создатель
class LoggerFactory(ABC):

    @abstractmethod
    def create_strategy(self) -> LoggerStrategy:
        pass

    def create_logger(self) -> "Logger":
        return Logger(self.create_strategy())

# создаёт стратегию консоль
class ConsoleLoggerFactory(LoggerFactory):
    def create_strategy(self) -> LoggerStrategy:
        return LoggerConsole()

# создаёт стратегию файл
class FileLoggerFactory(LoggerFactory):
    def __init__(self, file: str | Path = "application.logs") -> None:
        self.file = Path(file)

    def create_strategy(self) -> LoggerStrategy:
        return LoggerFile(self.file)

# создаёт стратегию файл в верхнем регистре
class UpperFileLoggerFactory(LoggerFactory):
    def __init__(self, file: str | Path = "application.logs") -> None:
        self.file = Path(file)

    def create_strategy(self) -> LoggerStrategy:
        return LoggerFileUpper(self.file)