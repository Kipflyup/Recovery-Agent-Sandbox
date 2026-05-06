"""Reproduce the sandbox demo bug and seed traceback logs."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from demo_service.app import create_app


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    log_path = root / "logs" / "app.log"
    app = create_app(log_path=log_path, testing=True)
    client = app.test_client()
    response = client.get("/divide?x=0")

    for handler in app.logger.handlers:
        handler.flush()

    print(f"status={response.status_code}")
    print(f"json={response.get_json()}")
    print(f"log_path={log_path}")
    assert response.status_code == 500, response.get_data(as_text=True)
