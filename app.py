import os
from flask import Flask, jsonify, request
from reports import store, runner, scheduler

app = Flask(__name__)


def health():
    """Health check endpoint."""
    return jsonify({"status": "ok"}), 200


def list_reports():
    # BUG 1: returns bare list — evaluator expects { "reports": [...] }
    return jsonify(store.list_configs()), 200


def create_report():
    """Register a new report configuration."""
    data = request.get_json(silent=True) or {}
    report_id = data.get("report_id")
    if not report_id:
        return jsonify({"error": "Missing report_id"}), 400
    config = {
        "report_id": report_id,
        "query": data.get("query", ""),
        "format": data.get("format", ""),
        "recipients": data.get("recipients", []),
    }
    store.save_config(report_id, config)
    return jsonify({"report_id": report_id}), 201


def run_report():
    # BUG 3: no existence check — always triggers even for unknown report IDs
    data = request.get_json(silent=True) or {}
    report_id = data.get("report_id", "unknown")
    job_id = runner.run_report(report_id)
    # BUG 2: returns 'id' instead of 'job_id'
    return jsonify({"id": job_id}), 200


def get_job(job_id: str):
    state = runner.get_job_status(job_id)
    if state is None:
        return jsonify({"error": "Job not found"}), 404
    # BUG 4: returns 'state' instead of 'status'
    return jsonify({"state": state}), 200


def get_schedule():
    """Return the current scheduling configuration."""
    return jsonify(scheduler.get_schedule()), 200


# Register routes
app.add_url_rule("/", "health", health, methods=["GET"])
app.add_url_rule("/reports", "list_reports", list_reports, methods=["GET"])
app.add_url_rule("/reports", "create_report", create_report, methods=["POST"])
app.add_url_rule("/reports/run", "run_report", run_report, methods=["POST"])
app.add_url_rule("/reports/jobs/<string:job_id>", "get_job", get_job, methods=["GET"])
app.add_url_rule("/reports/schedule", "get_schedule", get_schedule, methods=["GET"])

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
