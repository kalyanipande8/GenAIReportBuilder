// Authored-but-unexecuted reference. A full React build toolchain is not
// practical to run in this environment; the real, executed frontend is
// static/index.html (plain HTML/JS calling the same /api/query endpoint
// this component would call).
import React, { useState } from "react";

export default function ReportBuilder() {
  const [query, setQuery] = useState("");
  const [routed, setRouted] = useState(null);
  const [report, setReport] = useState(null);

  async function handleSubmit() {
    const res = await fetch("/api/query", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });
    const data = await res.json();
    setRouted(data.routed_to);
    setReport(data.report);
  }

  return (
    <div className="report-builder">
      <h1>GenAIReportBuilder</h1>
      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Ask a question across 15 data sources..."
      />
      <button onClick={handleSubmit}>Ask</button>
      {routed && <pre>{JSON.stringify(routed, null, 2)}</pre>}
      {report && <pre>{report.summary}</pre>}
    </div>
  );
}
