'''
supabase_store.py
-----------------
Cloud-synced application history for the Auto Job Applier.

The classic bot appends every submitted / failed job to CSV files under
`all excels/`.  This module mirrors those rows into a Supabase (Postgres)
project so history is durable, queryable and available across machines.

Design goals
============
* **Additive & non-breaking.**  CSV stays the source of truth; this only *adds*
  a cloud copy.  If Supabase is not configured, every call is a silent no-op.
* **Zero heavy dependencies.**  Talks to Supabase's PostgREST endpoint with the
  Python standard library (`urllib`), so it runs on the repo's Python 3.9 with
  nothing extra to install.  (Set SUPABASE_URL + SUPABASE_KEY to enable.)
* **Never breaks the bot.**  All network / config errors are swallowed and
  logged; a failed cloud write must never abort a real job application.

Schema lives in `supabase_schema.sql` (apply it once via Supabase Studio or the
Supabase MCP server bundled by supabase-plugin).
'''

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

from .config import integration_config


# Map the CSV headers used in runAiBot.py -> Supabase column names.
APPLIED_COLUMN_MAP = {
    "Job ID": "job_id",
    "Title": "title",
    "Company": "company",
    "Work Location": "work_location",
    "Work Style": "work_style",
    "About Job": "about_job",
    "Experience required": "experience_required",
    "Skills required": "skills_required",
    "HR Name": "hr_name",
    "HR Link": "hr_link",
    "Resume": "resume",
    "Re-posted": "reposted",
    "Date Posted": "date_posted",
    "Date Applied": "date_applied",
    "Job Link": "job_link",
    "External Job link": "external_job_link",
    "Questions Found": "questions_found",
    "Connect Request": "connect_request",
}

FAILED_COLUMN_MAP = {
    "Job ID": "job_id",
    "Job Link": "job_link",
    "Resume Tried": "resume_tried",
    "Date listed": "date_listed",
    "Date Tried": "date_tried",
    "Assumed Reason": "assumed_reason",
    "Stack Trace": "stack_trace",
    "External Job link": "external_job_link",
    "Screenshot Name": "screenshot_name",
}

_BOOL_COLUMNS = {"reposted"}


def _log(msg: str) -> None:
    try:
        from modules.helpers import print_lg
        print_lg(msg)
    except Exception:
        print(msg)


def is_enabled() -> bool:
    '''True only when both SUPABASE_URL and SUPABASE_KEY are configured.'''
    return integration_config.supabase_enabled


def _coerce(column: str, value: Any) -> Any:
    if value is None:
        return None
    if column in _BOOL_COLUMNS:
        if isinstance(value, bool):
            return value
        return str(value).strip().lower() in ("true", "1", "yes", "reposted")
    # Postgres text columns: stringify everything else (sets, datetimes, lists).
    if isinstance(value, (str, int, float)):
        return value
    return str(value)


def _normalize(record: Dict[str, Any], column_map: Dict[str, str]) -> Dict[str, Any]:
    '''Translate a CSV-style record into a Supabase row dict.'''
    row: Dict[str, Any] = {}
    for csv_key, value in record.items():
        col = column_map.get(csv_key)
        if col:
            row[col] = _coerce(col, value)
    return row


def _post(table: str, row: Dict[str, Any], upsert: bool = False) -> bool:
    if not is_enabled():
        return False
    base = integration_config.supabase_url.rstrip("/")
    key = integration_config.supabase_key
    url = f"{base}/rest/v1/{table}"
    prefer = "return=minimal"
    if upsert:
        prefer += ",resolution=merge-duplicates"
    data = json.dumps(row).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("apikey", key)
    req.add_header("Authorization", f"Bearer {key}")
    req.add_header("Content-Type", "application/json")
    req.add_header("Prefer", prefer)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return 200 <= resp.status < 300
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:300]
        _log(f"[supabase] {table} insert HTTP {exc.code}: {detail}")
    except Exception as exc:  # network down, bad URL, timeout...
        _log(f"[supabase] {table} insert failed: {exc}")
    return False


# -- public API used by runAiBot.py ------------------------------------------
def mirror_applied(record: Dict[str, Any]) -> bool:
    '''Mirror a successful application (CSV-style dict) to Supabase.'''
    if not is_enabled():
        return False
    row = _normalize(record, APPLIED_COLUMN_MAP)
    return _post("applied_jobs", row, upsert=True)


def mirror_failed(record: Dict[str, Any]) -> bool:
    '''Mirror a failed application (CSV-style dict) to Supabase.'''
    if not is_enabled():
        return False
    row = _normalize(record, FAILED_COLUMN_MAP)
    return _post("failed_jobs", row, upsert=False)


def diagnostics() -> Dict[str, Any]:
    return {
        "enabled": is_enabled(),
        "url": integration_config.supabase_url or "",
        "applied_columns": list(APPLIED_COLUMN_MAP.values()),
        "failed_columns": list(FAILED_COLUMN_MAP.values()),
    }


def self_test() -> bool:
    '''
    Offline sanity check of the normalization logic (no network needed).
    Returns True if a representative record maps to the expected columns.
    '''
    sample = {
        "Job ID": "1234567890",
        "Title": "Senior Python Engineer",
        "Company": "Acme Corp",
        "Re-posted": True,
        "Skills required": ["python", "aws"],
        "Questions Found": {"years?", "sponsorship?"},
    }
    row = _normalize(sample, APPLIED_COLUMN_MAP)
    assert row["job_id"] == "1234567890", row
    assert row["reposted"] is True, row
    assert isinstance(row["skills_required"], str), row
    assert isinstance(row["questions_found"], str), row
    return True


if __name__ == "__main__":
    ok = self_test()
    print(json.dumps(diagnostics(), indent=2))
    print("self_test:", "PASS" if ok else "FAIL")
