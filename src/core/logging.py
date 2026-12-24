from typing import Optional, Dict
import json
import logging
from core.config import settings


class AppLogger:
    def __init__(self):
        self._logger = logging.getLogger(settings.APP_NAME)
        if settings.ENVIRONMENT == "development" or settings.VERBOSE_LOGS:
            self._logger.setLevel(logging.INFO)

    def info(
        self, message: str, *, code: Optional[str] = None, ref: Optional[Dict] = None
    ):
        self._logger.info(
            message,
            extra=get_extra_logs(code, ref),
        )

    def warning(
        self, message: str, *, code: Optional[str] = None, ref: Optional[Dict] = None
    ):
        self._logger.warning(
            message,
            extra=get_extra_logs(code, ref),
        )

    def error(
        self,
        message: str,
        *,
        code: Optional[str] = None,
        ref: Optional[Dict] = None,
        exc: Optional[Exception] = None,
    ):
        self._logger.error(
            message,
            extra=get_extra_logs(code, ref),
            exc_info=exc,
        )


def get_extra_logs(code: str = None, ref: Optional[Dict] = None) -> Dict:
    extra = {}

    if code is not None:
        extra["code"] = code

    if ref is not None:
        extra["reference"] = ref

    return extra


class CustomFormatter(logging.Formatter):
    def format(self, record):
        if hasattr(record, "reference"):
            record.reference = json.dumps(record.reference)

        level = record.levelname[:2]

        parts = [
            f"{level}:",
            "%(asctime)s",
        ]
        if hasattr(record, "code"):
            parts.append(f"[{record.code.ljust(25)}]")

        parts.append("%(message)s")

        if hasattr(record, "reference"):
            parts.append("%(reference)s")

        formatter = logging.Formatter(
            "    ".join(parts),
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        return formatter.format(record)


def setup_logging() -> None:
    formatter = CustomFormatter()

    handler = logging.StreamHandler()
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.WARNING)

    root_logger.handlers.clear()
    root_logger.addHandler(handler)


logger = AppLogger()
