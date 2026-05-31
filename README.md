# Automated Report Generator

An in-memory report configuration and job-execution service built with Flask.
All state resets on server restart.

## Installation

```bash
pip install -r requirements.txt --quiet
```

## Starting the Server

```bash
python app.py
```

Starts on port **8000** by default. Override with the `PORT` environment variable.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT`   | `8000`  | Port the server listens on |
| `ENV`    | —       | Runtime environment (e.g. `test`, `production`) |

## Endpoints

### `GET /` — Health Check
Returns HTTP 200.
```json
{"status": "ok"}
```

### `GET /reports` — List Report Configs
Returns all registered report configurations. The `reports` key is always present.
```json
{"reports": [{"report_id": "r1", "query": "SELECT *", "format": "csv", "recipients": ["a@b.com"]}]}
```

### `POST /reports` — Register a Report Config
```json
{"report_id": "r1", "query": "SELECT * FROM sales", "format": "csv", "recipients": ["analyst@corp.com"]}
```
Response (201):
```json
{"report_id": "r1"}
```

### `POST /reports/run` — Trigger a Report Job
```json
{"report_id": "r1"}
```
Response (202):
```json
{"job_id": "aB3xYzKw"}
```
Returns 404 if the `report_id` does not exist.

### `GET /reports/jobs/{id}` — Get Job Status
Response (200):
```json
{"status": "complete"}
```
Valid status values: `pending`, `running`, `complete`, `failed`.
Returns 404 if the job ID does not exist.

### `GET /reports/schedule` — Get Scheduling Config
```json
{"interval_minutes": 60, "timezone": "UTC", "enabled": true}
```

## How Report Configs Are Registered and Triggered

1. POST to `/reports` with a JSON body to register a config under a `report_id`.
2. POST to `/reports/run` with `{"report_id": "..."}` to trigger execution.
3. The response includes a `job_id` which can be polled via `GET /reports/jobs/{job_id}`.

## Job Status Tracking

Jobs are tracked in an in-memory dict (`job_id → status`). Jobs run synchronously and
are immediately marked `"complete"`. The dict resets on server restart.

## Scheduling Design

The schedule config is a static dict returned by `reports/scheduler.py`:
- `interval_minutes`: how often reports would be triggered automatically
- `timezone`: timezone for scheduling (default UTC)
- `enabled`: whether scheduled runs are active
