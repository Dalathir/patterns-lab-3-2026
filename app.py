from factory_method import ConsoleLoggerFactory, FileLoggerFactory, UpperFileLoggerFactory
from strategy import LogLevel

def main() -> None:
    # в консоль
    console = ConsoleLoggerFactory().create_logger()
    console.log(LogLevel.INFO, "Application started")

    # в файл
    file_logger = FileLoggerFactory("logs/app.log").create_logger()
    file_logger.log(LogLevel.WARN, "Low disk space")

    # в файл, верхним регистром
    upper_logger = UpperFileLoggerFactory("logs/app.log").create_logger()
    upper_logger.log(LogLevel.ERROR, "Example error")


if __name__ == "__main__":
    main()
