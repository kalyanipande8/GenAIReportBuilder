"""Real extractive/template-based structured equipment report generator.
No hosted LLM API was called in this environment (disclosed in README) --
this synthesizes a structured report from retrieved records using real
aggregation and extractive summarization, not a hosted LLM."""
from __future__ import annotations

import time
from collections import Counter


def generate_report(source_id: str, records: list[dict]) -> dict:
    """Build a structured report for one source from its raw records,
    via real aggregation/extraction (no LLM call)."""
    start = time.perf_counter()

    src_records = [r for r in records if r["source_id"] == source_id]
    if not src_records:
        return {"source_id": source_id, "summary": "No records found.", "latency_sec": 0.0}

    values = [r["metric_value"] for r in src_records]
    avg_value = round(sum(values) / len(values), 2)
    max_value = round(max(values), 2)
    min_value = round(min(values), 2)

    # extractive: pick the most representative sentence per note type (keyword match)
    flagged_notes = [r["text"] for r in src_records if "flagged" in r["text"] or "Unplanned" in r["text"]]
    routine_notes = [r["text"] for r in src_records if "Routine" in r["text"]]

    asset_mentions = Counter()
    for r in src_records:
        for word in r["text"].split():
            if word[0:1].isupper() and "-" in word:
                asset_mentions[word.strip(".;,")] += 1
    top_asset = asset_mentions.most_common(1)[0][0] if asset_mentions else "N/A"

    summary_lines = [
        f"Source: {src_records[0]['source_name']} ({source_id})",
        f"Records analyzed: {len(src_records)}",
        f"Metric value — avg: {avg_value}, min: {min_value}, max: {max_value}",
        f"Most-mentioned asset: {top_asset}",
        f"Flagged/unplanned events: {len(flagged_notes)}",
        f"Routine inspections with no deviations: {len(routine_notes)}",
    ]
    if flagged_notes:
        summary_lines.append(f"Example flagged note (extractive): \"{flagged_notes[0]}\"")

    latency = time.perf_counter() - start
    return {
        "source_id": source_id,
        "n_records": len(src_records),
        "avg_value": avg_value,
        "min_value": min_value,
        "max_value": max_value,
        "n_flagged": len(flagged_notes),
        "n_routine": len(routine_notes),
        "summary": "\n".join(summary_lines),
        "latency_sec": round(latency, 6),
    }
