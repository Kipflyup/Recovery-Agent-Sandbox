"""Tiny sandbox Flask service used for Service Recovery Agent live PR acceptance."""

from __future__ import annotations

from pathlib import Path

from flask import Flask, abort, jsonify, request


DEFAULT_LOG_PATH = Path(__file__).resolve().parents[1] / "logs" / "app.log"


def create_app(*, log_path: str | Path | None = None, testing: bool = False) -> Flask:
    app = Flask(__name__)
    app.testing = testing
    app.config["PROPAGATE_EXCEPTIONS"] = testing
    app.config["LOG_PATH"] = str(Path(log_path or DEFAULT_LOG_PATH))

    @app.route("/divide")
    def divide() -> object:
        raw = request.args.get("x", "")
        try:
            denominator = parse_denominator(raw)
        except ValueError as exc:
            abort(400, description=f"invalid denominator: {raw!r}")
        return jsonify(result=100 / denominator)

    return app


def parse_denominator(raw: str) -> int:
    """Parse the denominator from a request parameter."""

    return int(raw)
