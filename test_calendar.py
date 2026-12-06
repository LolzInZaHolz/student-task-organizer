from datetime import date, timedelta


def add_task(client, course, title, due_date, hours, kind="assignment"):
    response = client.post(
        "/api/tasks",
        json={
            "course_id": course["id"],
            "title": title,
            "type": kind,
            "due_date": due_date,
            "effort_hours": hours,
        },
    )
    assert response.status_code == 201
    return response.json()


def test_week_places_tasks_on_their_day(client, course):
    add_task(client, course, "Essay", "2026-12-09", 3.0)

    response = client.get("/api/calendar/week?start=2026-12-07")
    assert response.status_code == 200
    body = response.json()
    assert body["start"] == "2026-12-07"
    assert body["end"] == "2026-12-13"
    assert len(body["days"]) == 7
    assert body["days"][2]["weekday"] == "Wednesday"
    assert body["days"][2]["tasks"][0]["title"] == "Essay"
    assert body["days"][2]["tasks"][0]["course_name"] == "Software Engineering"
    assert body["days"][2]["tasks"][0]["course_color"] is None
    assert body["total_effort_hours"] == 3.0


def test_week_sums_effort_across_days(client, course):
    add_task(client, course, "Essay", "2026-12-07", 3.0)
    add_task(client, course, "Exam", "2026-12-10", 2.5, kind="exam")

    body = client.get("/api/calendar/week?start=2026-12-07").json()
    assert body["total_effort_hours"] == 5.5


def test_week_normalises_any_day_to_monday(client):
    body = client.get("/api/calendar/week?start=2026-12-10").json()
    assert body["start"] == "2026-12-07"
    assert body["end"] == "2026-12-13"


def test_empty_week(client):
    body = client.get("/api/calendar/week?start=2026-12-07").json()
    assert body["total_effort_hours"] == 0
    assert all(day["tasks"] == [] for day in body["days"])


def test_week_defaults_to_current_monday(client):
    body = client.get("/api/calendar/week").json()
    today = date.today()
    expected = today - timedelta(days=today.weekday())
    assert body["start"] == expected.isoformat()


def test_week_rejects_bad_date(client):
    assert client.get("/api/calendar/week?start=not-a-date").status_code == 422
