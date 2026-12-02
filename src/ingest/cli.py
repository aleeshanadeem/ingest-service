import argparse
import sys

from ingest import __version__
from ingest.config import load_settings


def main(argv: list[str] | None = None) -> int:
    """Command-line entry point for the ingestion service."""
    parser = argparse.ArgumentParser(
        prog="ingest",
        description="Northwind Logistics Data Ingestion Service",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.parse_args(argv)
    settings = load_settings()
    print(
        f"ingest v{__version__} initialized "
        f"(env={settings.app_env}, max_upload_mb={settings.app_max_upload_mb})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())