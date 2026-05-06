import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from demo_service.app import create_app


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    log_path = root / "logs" / "app.log"
    app = create_app(log_path=log_path, testing=True)
    client = app.test_client()
    try:
        client.get("/divide?x=0")
    except Exception:
        log_path.write_text(traceback.format_exc(), encoding="utf-8")
        raise
