import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from demo_service.app import create_app


app = create_app(testing=True)
client = app.test_client()

resp = client.get("/divide?x=4")
assert resp.status_code == 200
assert resp.get_json() == {"numerator": 100.0, "denominator": 4.0, "result": 25.0}

resp = client.get("/divide?x=0")
assert resp.status_code in {400, 422}

resp = client.get("/divide")
assert resp.status_code == 200
assert resp.get_json() == {"numerator": 100.0, "denominator": 1.0, "result": 100.0}

resp = client.get("/bug")
assert resp.status_code in {400, 422}

print("sandbox validation passed")
