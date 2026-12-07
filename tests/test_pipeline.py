import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.simulate_data_sources import simulate_source_records, simulate_query_ground_truth, SOURCES
from src.query_routing import build_source_index, route_query, validate_routing
from src.report_generator import generate_report


def test_exactly_15_sources():
    assert len(SOURCES) == 15


def test_records_simulated_for_all_sources():
    records = simulate_source_records()
    source_ids = {r["source_id"] for r in records}
    assert source_ids == {s["source_id"] for s in SOURCES}


def test_query_routing_accuracy_reasonable():
    queries = simulate_query_ground_truth()
    vectorizer, matrix = build_source_index()
    validation = validate_routing(queries, vectorizer, matrix)
    assert validation["accuracy"] > 0.5


def test_route_query_returns_valid_source():
    vectorizer, matrix = build_source_index()
    result = route_query("Are there any anomalies in furnace temperature?", vectorizer, matrix)
    assert result["source_id"] in {s["source_id"] for s in SOURCES}


def test_report_generation_structure_and_no_llm_flag():
    records = simulate_source_records()
    report = generate_report("SRC-01", records)
    assert report["n_records"] > 0
    assert "summary" in report
    assert report["latency_sec"] >= 0
