import subprocess
import sys


def test_version_cli() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "ingest.cli", "--version"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "0.1.0" in result.stdout