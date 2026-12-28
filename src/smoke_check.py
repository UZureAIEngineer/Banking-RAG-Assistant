"""Run the Phase 01 Module 01C foundation smoke check."""
from pathlib import Path
from src.logging_utils import ExecutionTimer, configure_logger
from src.validation_utils import load_settings


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    logger = configure_logger(root)
    with ExecutionTimer(logger, "PH01-M01C"):
        settings = load_settings(root / "config" / "settings.yaml")
        logger.info("VALIDATION | config_sections=%s", sorted(settings.keys()))
        logger.info("OUTPUT | log_file=%s", root / "logs" / "phase01_module01c.log")
        print("[PASS] Phase 01 Module 01C configuration and logging smoke check")


if __name__ == "__main__":
    main()
