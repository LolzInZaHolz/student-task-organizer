"""Executable Gherkin scenarios (pytest-bdd).

The brief asks for at least five passing Gherkin scenarios. These run against
the same in-memory app and fixtures as the rest of the test suite, so they are
part of the normal ``pytest`` run and the CI coverage gate.
"""

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios(
    "features/courses.feature",
    "features/tasks.feature",
    "features/calendar.feature",
    "features/warnings.feature",
)


@pytest.fixture
def ctx():
    return {}


@given("the course list is empty", target_fixture="ctx")
def empty_course_list(client):
    assert client.get("/api/courses").json() == []
    return {}


@given(parsers.parse('I have a course named "{name}"'), target_fixture="ctx")
def have_course(client, name):
    response = client.post("/api/courses", json={"name": name})
    assert response.status_code == 201
    return {"course": response.json()}


@given("no course exists with id 999")
def no_course_999(client):
    assert client.get("/api/courses/999").status_code == 404


@given(parsers.parse('I have a task due on "{due_date}" with {hours:g} hours of effort'))
def have_task_due(client, ctx, due_date, hours):
    response = client.post(
        "/api/tasks",
        json={
            "course_id": ctx["course"]["id"],
            "title": "Normalisation essay",
            "type": "assignment",
            "due_date": due_date,
            "effort_hours": hours,
        },
    )
    assert response.status_code == 201
    ctx["task"] = response.json()


@given(parsers.parse('I have an open task titled "{title}"'))
def have_open_task(client, ctx, title):
    response = client.post(
        "/api/tasks",
        json={
            "course_id": ctx["course"]["id"],
            "title": title,
            "type": "assignment",
            "due_date": "2026-12-10",
            "effort_hours": 2,
        },
    )
    assert response.status_code == 201
    ctx["task"] = response.json()


@given(parsers.parse('I have two exams due on "{due_date}"'))
def have_two_exams(client, ctx, due_date):
    ctx["exams"] = []
    for title in ("Database final", "Algorithms final"):
        response = client.post(
            "/api/tasks",
            json={
                "course_id": ctx["course"]["id"],
                "title": title,
                "type": "exam",
                "due_date": due_date,
                "effort_hours": 2,
            },
        )
        assert response.status_code == 201
        ctx["exams"].append(response.json())


@given(parsers.parse('I have four assignments due on "{first}" and "{second}"'))
def have_four_assignments(client, ctx, first, second):
    for index, due_date in enumerate((first, first, second, second), start=1):
        response = client.post(
            "/api/tasks",
            json={
                "course_id": ctx["course"]["id"],
                "title": f"Assignment {index}",
                "type": "assignment",
                "due_date": due_date,
                "effort_hours": 1,
            },
        )
        assert response.status_code == 201


@given("the first exam is completed")
def complete_first_exam(client, ctx):
    response = client.patch(
        f"/api/tasks/{ctx['exams'][0]['id']}", json={"completed": True}
    )
    assert response.status_code == 200


@given("I have no tasks")
def no_tasks(client):
    assert client.get("/api/tasks").json() == []


@when(
    parsers.parse('I add a course named "{name}" with code "{code}"'),
    target_fixture="ctx",
)
def add_course(client, name, code):
    response = client.post("/api/courses", json={"name": name, "code": code})
    return {"response": response, "course": response.json()}


@when(parsers.parse('I add another course named "{name}"'))
def add_duplicate_course(client, ctx, name):
    ctx["response"] = client.post("/api/courses", json={"name": name})


@when(
    parsers.parse(
        'I add an assignment titled "{title}" due on "{due_date}" '
        "with {hours:g} hours of effort"
    )
)
def add_assignment(client, ctx, title, due_date, hours):
    response = client.post(
        "/api/tasks",
        json={
            "course_id": ctx["course"]["id"],
            "title": title,
            "type": "assignment",
            "due_date": due_date,
            "effort_hours": hours,
        },
    )
    assert response.status_code == 201
    ctx["task"] = response.json()


@when("I mark the task as completed")
def mark_completed(client, ctx):
    response = client.patch(
        f"/api/tasks/{ctx['task']['id']}", json={"completed": True}
    )
    assert response.status_code == 200
    ctx["task"] = response.json()


@when(parsers.parse("I add a task for course {course_id:d}"))
def add_task_for_course(client, ctx, course_id):
    ctx["response"] = client.post(
        "/api/tasks",
        json={
            "course_id": course_id,
            "title": "Ghost task",
            "type": "assignment",
            "due_date": "2026-12-10",
            "effort_hours": 1,
        },
    )


@when(parsers.parse('I open the week starting "{start}"'))
def open_week(client, ctx, start):
    response = client.get(f"/api/calendar/week?start={start}")
    assert response.status_code == 200
    ctx["week"] = response.json()


@when("I load the warnings")
def load_warnings(client, ctx):
    response = client.get("/api/warnings")
    assert response.status_code == 200
    ctx["warnings"] = response.json()["warnings"]


@then("the course appears in my course list")
def course_in_list(client, ctx):
    names = [course["name"] for course in client.get("/api/courses").json()]
    assert ctx["course"]["name"] in names


@then("the course has a generated id")
def course_has_id(ctx):
    assert ctx["course"]["id"] >= 1


@then(parsers.parse("the API responds with status {code:d}"))
def api_status(ctx, code):
    assert ctx["response"].status_code == code


@then(parsers.parse('the task is stored with type "{task_type}"'))
def task_type(ctx, task_type):
    assert ctx["task"]["type"] == task_type


@then("the task is open")
def task_open(ctx):
    assert ctx["task"]["completed"] is False


@then("the task is reported as completed")
def task_completed(ctx):
    assert ctx["task"]["completed"] is True


@then(parsers.parse("the task appears on {weekday}"))
def task_on_weekday(ctx, weekday):
    day = next(day for day in ctx["week"]["days"] if day["weekday"] == weekday)
    assert [task["title"] for task in day["tasks"]] == ["Normalisation essay"]


@then(parsers.parse("the week needs {hours:g} hours of effort"))
def week_effort(ctx, hours):
    assert ctx["week"]["total_effort_hours"] == hours


@then(parsers.parse('the week starts on "{start}"'))
def week_starts(ctx, start):
    assert ctx["week"]["start"] == start


@then(parsers.parse('I see one exam clash warning for "{due_date}"'))
def exam_clash(ctx, due_date):
    clashes = [
        warning
        for warning in ctx["warnings"]
        if warning["type"] == "exam_clash"
    ]
    assert len(clashes) == 1
    assert clashes[0]["date"] == due_date


@then("I see one overload warning")
def overload(ctx):
    overloads = [
        warning for warning in ctx["warnings"] if warning["type"] == "overload"
    ]
    assert len(overloads) == 1


@then("there are no warnings")
def no_warnings(ctx):
    assert ctx["warnings"] == []
