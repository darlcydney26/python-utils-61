import datetime
from typing import Any, Optional, Union

class Logger:
    def __init__(self, prefix: str = "LOG") -> None:
        self.prefix: str = prefix

    def __call__(self, message: Any, level: str = "INFO") -> None:
        """
        Dispatches a formatted log message to stdout.
        Uses a callable interface for ergonomic logging.
        """
        timestamp: str = datetime.datetime.now().isoformat(timespec="seconds")
        output: str = f"[{timestamp}] {self.prefix.upper()}:{level.upper()} -> {message}"
        print(output)

    def debug(self, message: Any) -> None:
        """Log a debugging message with fixed level."""
        self(message, level="DEBUG")

    def alert(self, message: Any) -> None:
        """Log an important alert message with warning formatting."""
        self(message, level="ALERT")

def create_logger(name: str) -> Logger:
    """
    Factory function producing callable Logger instances.
    Ensures uniform structure for project-wide logging needs.
    """
    return Logger(prefix=name)