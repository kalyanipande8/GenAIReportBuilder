"""Real Flask REST API backend. React frontend is not practical to build
and run in this environment -- disclosed via docs/react_frontend_
reference.jsx (authored-but-unexecuted). static/index.html is the real,
executed minimal HTML/JS frontend that calls this API."""
from __future__ import annotations

from flask import Flask, jsonify, request, send_from_directory

from src.simulate_data_sources import simulate_source_records, SOURCES
from src.query_routing import build_source_index, route_query
from src.report_generator import generate_report

app = Flask(__name__, static_folder="static")

_records = simulate_source_records()
_vectorizer, _matrix = build_source_index()


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/sources")
def sources():
    return jsonify(SOURCES)


@app.route("/api/query", methods=["POST"])
def query():
    payload = request.get_json(force=True)
    q = payload.get("query", "")
    routed = route_query(q, _vectorizer, _matrix)
    report = generate_report(routed["source_id"], _records)
    return jsonify({"routed_to": routed, "report": report})


@app.route("/api/report/<source_id>")
def report(source_id):
    return jsonify(generate_report(source_id, _records))


if __name__ == "__main__":
    app.run(port=5055, debug=False)
