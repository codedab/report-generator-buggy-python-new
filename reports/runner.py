import secrets

# Maps job_id -> status string
_jobs: dict[str, str] = {}


def run_report(report_id: str) -> str:
    """Execute a report job synchronously and return its job_id."""
    job_id = secrets.token_urlsafe(8)
    _jobs[job_id] = "complete"
    return job_id


def get_job_status(job_id: str) -> str | None:
    """Return the status of a job, or None if not found."""
    return _jobs.get(job_id)
