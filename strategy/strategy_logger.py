from abc import ABC, abstractmethod
from datetime import datetime
from enum import Enum
from pathlib import Path


class LogLevel(str, Enum):
    TRACE = "TRACE"
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"
    FATAL = "FATAL"

# интерфейс стратегии
class LoggerStrategy(ABC):
    @abstractmethod
    def log(self, msg: str) -> str:
        pass

# Стратегия консоль
class LoggerConsole(LoggerStrategy):
    def log(self, msg: str) -> str:
        print(msg)
        return msg

# Стратегия файл
class LoggerFile(LoggerStrategy):
    def __init__(self, file: str | Path = "application.log") -> None:
        self.file = Path(file)

    def write(self, text: str) -> None:
        self.file.parent.mkdir(parents=True, exist_ok=True)
        with self.file.open("a", encoding="utf-8") as stream:
            stream.write(text + "\n")

    def log(self, msg: str) -> str:
        self.write(msg)
        return msg

# Стратегия файл в верхнем регистре
class LoggerFileUpper(LoggerFile):
    def log(self, msg: str) -> str:
        self.write(msg.upper())
        return msg

# журналирование
class Logger:
    def __init__(self, strategy: LoggerStrategy) -> None:
        self.strategy = strategy

    def _format(self, level: LogLevel, msg: str) -> str:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return f"{timestamp} [{level.value}] {msg}"

    def set_strategy(self, strategy: LoggerStrategy) -> None:
        self.strategy = strategy

    def log(self, level: LogLevel, msg: str) -> str:
        if not isinstance(level, LogLevel):
            raise ValueError(f"Несуществующий уровень: {level!r}")
        return self.strategy.log(self._format(level, msg))
