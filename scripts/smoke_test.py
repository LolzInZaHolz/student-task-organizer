"""Deployment smoke test for the Student Task Organizer.

Usage:
    python scripts/smoke_test.py <base-url>

Defaults to http://127.0.0.1:8000 if no URL is given.

Checks:
    1. GET /api/health returns {"status": "ok"}
    2. POST /api/courses creates a course (unique name)
    3. POST /api/tasks creates a task linked to that course
    4. GET /api/calendar/week returns 7 days
    5. GET /api/warnings returns 200

Exits 0 only if every check passes.
"""

import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from datetime import date, timedelta


BASE_URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
BASE_URL = BASE_URL.rstrip("/")

HEADERS = {"Content-Type": "application/json"}
TIMEOUT = 10  # seconds per request

# Some deployments use self-signed or expired certs; allow it for the smoke test.
_SSL = ssl.create_default_context()
_SSL.check_hostname = False
_SSL.verify_mode = ssl.CERT_NONE


def req(method, path, data=None):
    """Send an HTTP request and return (status_code, body_dict_or_raw)."""
    url = f"{BASE_URL}{path}"
    body = json.dumps(data).encode() if data else None
    r = urllib.request.Request(url, data=body, headers=HEADERS, method=method)
    try:
        resp = urllib.request.urlopen(r, timeout=TIMEOUT, context=_SSL)
        raw = resp.read()
        try:
            return resp.status, json.loads(raw)
        except json.JSONDecodeError:
            return resp.status, raw.decode(errors="replace")
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read().decode(errors="replace")
        except Exception:
            return e.code, ""


def smoke_test():
    """Run all checks. Return True if every check passes."""
    checks = [
        ("GET /api/health", lambda: check_health()),
        ("POST /api/courses", lambda: check_create_course()),
        ("POST /api/tasks", lambda: check_create_task()),
        ("GET /api/calendar/week", lambda: check_week()),
        ("GET /api/warnings", lambda: check_warnings()),
    ]
    all_passed = True
    for name, check_fn in checks:
        ok, detail = check_fn()
        status_str = "OK" if ok else "FAIL"
        print(f"{status_str}   {name}")
        if not ok:
            all_passed = False
            print(f"       Detail: {detail}")
    if all_passed:
        print(f"PASSED {BASE_URL}")
    else:
        print(f"FAILED {BASE_URL}")
    return all_passed


def check_health():
    status, body = req("GET", "/api/health")
    if status != 200:
        return False, f"status {status}"
    if isinstance(body, dict) and body.get("status") != "ok":
        return False, f"unexpected body {body}"
    return True, None


def check_create_course():
    course_name = f"Smoke {int(time.time())}"
    status, body = req("POST", "/api/courses", {"name": course_name, "code": "SMK101"})
    if status != 201:
        return False, f"status {status}"
    if not isinstance(body, dict) or "id" not in body:
        return False, "missing id in response"
    return True, f"id={body['id']}"


def check_create_task():
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    status, body = req("POST", "/api/courses", {"name": f"TaskCourse {int(time.time())}", "code": "TCK101"})
    if status != 201:
        return False, f"course creation failed: status {status}"
    course_id = body["id"]
    task_status, task_body = req("POST", "/api/tasks", {
        "title": "Smoke task",
        "type": "assignment",
        "course_id": course_id,
        "due_date": tomorrow,
        "effort_hours": 1,
    })
    if task_status != 201:
        return False, f"task creation failed: status {task_status}"
    return True, f"id={task_body['id']}"


def check_week():
    today = date.today()
    monday = today - timedelta(days=today.weekday())
    status, body = req("GET", f"/api/calendar/week?start={monday.isoformat()}")
    if status != 200:
        return False, f"status {status}"
    days = body.get("days", body.get("week", []))
    if len(days) != 7:
        return False, f"expected 7 days, got {len(days)}"
    return True, f"{len(days)} days"


def check_warnings():
    status, body = req("GET", "/api/warnings")
    if status != 200:
        return False, f"status {status}"
    return True, f"{len(body.get('warnings', []))} warnings"


if __name__ == "__main__":
    passed = smoke_test()
    sys.exit(0 if passed else 1)
