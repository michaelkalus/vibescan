"""The web container must not start serving when a migration fails."""
import os
import re
import subprocess
from pathlib import Path

import pytest

COMPOSE = Path(__file__).parent.parent / "docker-compose.yml"


def _start(tmp_path, failing):
    """Run the real start command with stubbed python and gunicorn, return their calls."""
    text = COMPOSE.read_text(encoding="utf-8")
    script = re.search(r'sh -c "(python manage\.py migrate.*?)"', text, re.S).group(1)
    calls = tmp_path / "calls"
    for name in ("python", "gunicorn"):
        stub = tmp_path / name
        stub.write_text(
            f'#!/bin/sh\necho "{name} $*" >> "{calls}"\n'
            f'case "$*" in *{failing}*) exit 1;; esac\n'
        )
        stub.chmod(0o755)
    env = {**os.environ, "PATH": f"{tmp_path}:{os.environ['PATH']}"}
    result = subprocess.run(["sh", "-c", " ".join(script.split())], env=env)
    return result.returncode, calls.read_text()


@pytest.mark.parametrize("failing", ["migrate", "collectstatic"])
def test_failed_step_stops_start(tmp_path, failing):
    code, calls = _start(tmp_path, failing)
    assert code != 0
    assert "gunicorn" not in calls


def test_existing_superuser_does_not_stop_start(tmp_path):
    code, calls = _start(tmp_path, "createsuperuser")
    assert code == 0
    assert "gunicorn" in calls
