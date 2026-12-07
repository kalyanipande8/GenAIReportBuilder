"""Simulate 15 raw sensor/historian data sources, each with a known topic,
independently of the query-routing logic that will later answer
natural-language-style queries across them."""
from __future__ import annotations

import numpy as np

SEED = 5521

SOURCES = [
    {"source_id": "SRC-01", "name": "Boiler Historian", "topic": "boiler temperature and pressure trends"},
    {"source_id": "SRC-02", "name": "Compressor Sensor Feed", "topic": "compressor vibration and current draw"},
    {"source_id": "SRC-03", "name": "Pump Station Log", "topic": "pump flow rate and cavitation events"},
    {"source_id": "SRC-04", "name": "HVAC Historian", "topic": "HVAC energy consumption and setpoint deviations"},
    {"source_id": "SRC-05", "name": "Chiller Plant Data", "topic": "chiller efficiency and refrigerant pressure"},
    {"source_id": "SRC-06", "name": "Conveyor Sensor Feed", "topic": "conveyor belt speed and motor load"},
    {"source_id": "SRC-07", "name": "Tank Level Historian", "topic": "storage tank level and fill-rate trends"},
    {"source_id": "SRC-08", "name": "Electrical Substation Log", "topic": "substation voltage and load balancing"},
    {"source_id": "SRC-09", "name": "Water Treatment Data", "topic": "water treatment pH and turbidity readings"},
    {"source_id": "SRC-10", "name": "Robotic Arm Telemetry", "topic": "robotic arm cycle time and torque anomalies"},
    {"source_id": "SRC-11", "name": "Furnace Historian", "topic": "furnace zone temperature and fuel consumption"},
    {"source_id": "SRC-12", "name": "Packaging Line QC Log", "topic": "packaging line defect rate and throughput"},
    {"source_id": "SRC-13", "name": "Fleet Telematics Feed", "topic": "vehicle fleet fuel usage and idle time"},
    {"source_id": "SRC-14", "name": "Generator Monitoring", "topic": "backup generator runtime and fuel reserves"},
    {"source_id": "SRC-15", "name": "Ambient Sensor Network", "topic": "facility ambient temperature and humidity"},
]

assert len(SOURCES) == 15

MAINTENANCE_NOTE_TEMPLATES = [
    "Routine inspection completed on {asset}; no deviations found.",
    "Observed elevated {metric} on {asset}; flagged for review.",
    "Preventive maintenance performed on {asset}; {metric} returned to baseline.",
    "Unplanned downtime on {asset} attributed to {metric} excursion.",
]


def simulate_source_records(n_records_per_source: int = 40, seed: int = SEED) -> list[dict]:
    rng = np.random.default_rng(seed)
    records = []
    for src in SOURCES:
        for i in range(n_records_per_source):
            asset = f"{src['name'].split()[0]}-{rng.integers(1, 20):02d}"
            metric = src["topic"].split(" and ")[-1]
            template = MAINTENANCE_NOTE_TEMPLATES[rng.integers(0, len(MAINTENANCE_NOTE_TEMPLATES))]
            text = template.format(asset=asset, metric=metric)
            value = float(rng.normal(50, 10))
            records.append({
                "source_id": src["source_id"],
                "source_name": src["name"],
                "record_id": f"{src['source_id']}-REC-{i:03d}",
                "text": text,
                "metric_value": round(value, 2),
            })
    return records


def simulate_query_ground_truth(seed: int = SEED) -> list[dict]:
    """Generate natural-language-style queries each mapped to a single
    known correct source_id, independently of the retrieval/routing logic,
    for later measurement of routing accuracy."""
    rng = np.random.default_rng(seed + 1)
    queries = []
    templates = [
        "What is the latest status of {topic}?",
        "Show me recent issues related to {topic}.",
        "Summarize {topic} for the last reporting period.",
        "Are there any anomalies in {topic}?",
    ]
    for src in SOURCES:
        for t in templates:
            queries.append({"query": t.format(topic=src["topic"]), "expected_source_id": src["source_id"]})
    rng.shuffle(queries)
    return queries


if __name__ == "__main__":
    records = simulate_source_records()
    queries = simulate_query_ground_truth()
    print(f"Simulated {len(records)} records across {len(SOURCES)} sources, {len(queries)} ground-truth queries")
