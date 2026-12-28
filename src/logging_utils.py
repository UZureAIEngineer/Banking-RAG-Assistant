"""Execution timing and structured logging for the Banking RAG portfolio."""
from __future__ import annotations
import logging
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter


def configure_logger(project_root: Path, name: str = "banking_rag") -> logging.Logger:
    log_dir = project_root / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.propagate = False
    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()
    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    file_handler = logging.FileHandler(log_dir / "phase01_module01c.log", encoding="utf-8")
    stream_handler = logging.StreamHandler()
    for handler in (file_handler, stream_handler):
        handler.setFormatter(fmt)
        logger.addHandler(handler)
    return logger


class ExecutionTimer:
    def __init__(self, logger: logging.Logger, module: str):
        self.logger = logger
        self.module = module

    def __enter__(self):
        self.started_at = datetime.now(timezone.utc)
        self.start_clock = perf_counter()
        self.logger.info("START | module=%s | utc=%s", self.module, self.started_at.isoformat())
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        ended_at = datetime.now(timezone.utc)
        duration = perf_counter() - self.start_clock
        status = "PASS" if exc_type is None else "FAIL"
        self.logger.info("END | module=%s | status=%s | utc=%s | duration_seconds=%.3f", self.module, status, ended_at.isoformat(), duration)
        return False
