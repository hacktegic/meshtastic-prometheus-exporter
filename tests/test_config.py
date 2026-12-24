import os
import subprocess
import sys


def test_prometheus_server_port_from_env_starts_http_server():
    env = dict(
        os.environ,
        PROMETHEUS_SERVER_ADDR="127.0.0.1",
        PROMETHEUS_SERVER_PORT="0",
        ENABLE_SENTRY="0",
        PYTHONPATH=os.pathsep.join(sys.path),
    )
    result = subprocess.run(
        [sys.executable, "-c", "import meshtastic_prometheus_exporter.__main__"],
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )

    assert result.returncode == 0, result.stdout + result.stderr
