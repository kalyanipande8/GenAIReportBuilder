import json
import os

from src.simulate_data_sources import simulate_source_records, simulate_query_ground_truth, SOURCES
from src.query_routing import build_source_index, validate_routing
from src.report_generator import generate_report


def main():
    records = simulate_source_records()
    queries = simulate_query_ground_truth()

    vectorizer, matrix = build_source_index()
    routing_validation = validate_routing(queries, vectorizer, matrix)

    sample_reports = []
    for src in SOURCES[:3]:
        sample_reports.append(generate_report(src["source_id"], records))

    all_latencies = [generate_report(s["source_id"], records)["latency_sec"] for s in SOURCES]
    avg_latency = round(sum(all_latencies) / len(all_latencies), 6)

    summary = {
        "n_sources": len(SOURCES),
        "n_records": len(records),
        "n_ground_truth_queries": len(queries),
        "query_routing_validation": routing_validation,
        "avg_report_generation_latency_sec": avg_latency,
        "sample_reports": sample_reports,
        "no_hosted_llm_used": True,
    }

    os.makedirs("results", exist_ok=True)
    with open("results/summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
