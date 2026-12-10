import { useEffect, useState } from "react";

function ModeratorView() {
  const [reports, setReports] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadReports() {
      try {
        const response = await fetch("http://127.0.0.1:8000/reports");

        if (!response.ok) {
          setError("We could not load the reports.");
          return;
        }

        const data = await response.json();
        setReports(data);
      } catch {
        setError("We could not connect to the report service.");
      }
    }

    loadReports();
  }, []);

  return (
    <main>
      <h1>Moderator Reports</h1>

      {error && <p role="alert">{error}</p>}

      {!error && reports.length === 0 && (
        <p>No reports have been submitted.</p>
      )}

      {reports.map((report) => (
        <article key={report.id}>
          <h2>Report #{report.id}</h2>

          <p>
            <strong>Arc:</strong> {report.arc_key}
          </p>

          <p>
            <strong>Review:</strong>{" "}
            {report.review_text || `Review #${report.review_index}`}
          </p>

          <p>
            <strong>Reason:</strong> {report.details}
          </p>

          <p>
            <strong>Status:</strong> {report.status}
          </p>
        </article>
      ))}
    </main>
  );
}

export default ModeratorView;