def add_deadline(client, course, title, due_date, kind="assignment", hours=1.0):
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


def warnings(client):
    response = client.get("/api/warnings")
    assert response.status_code == 200
    return response.json()["warnings"]


def test_two_exams_on_the_same_day(client, course):
    add_deadline(client, course, "DB final", "2026-12-10", "exam")
    add_deadline(client, course, "Algorithms final", "2026-12-10", "exam")

    result = warnings(client)
    assert len(result) == 1
    assert result[0]["type"] == "exam_clash"
    assert result[0]["date"] == "2026-12-10"
    assert len(result[0]["tasks"]) == 2
    assert result[0]["message"] == "2 exams on 2026-12-10"


def test_three_exams_produce_one_warning(client, course):
    for title in ("DB final", "Algorithms final", "Networks final"):
        add_deadline(client, course, title, "2026-12-10", "exam")

    clashes = [
        warning for warning in warnings(client) if warning["type"] == "exam_clash"
    ]
    assert len(clashes) == 1
    assert len(clashes[0]["tasks"]) == 3


def test_one_exam_is_not_a_clash(client, course):
    add_deadline(client, course, "DB final", "2026-12-10", "exam")
    assert warnings(client) == []


def test_assignments_do_not_count_as_exam_clashes(client, course):
    add_deadline(client, course, "Essay", "2026-12-10")
    add_deadline(client, course, "Lab report", "2026-12-10")
    assert warnings(client) == []


def test_completed_exam_does_not_clash(client, course):
    exam = add_deadline(client, course, "DB final", "2026-12-10", "exam")
    add_deadline(client, course, "Algorithms final", "2026-12-10", "exam")
    client.patch(f"/api/tasks/{exam['id']}", json={"completed": True})

    assert warnings(client) == []


def test_four_deadlines_in_two_days_is_an_overload(client, course):
    add_deadline(client, course, "One", "2026-12-10")
    add_deadline(client, course, "Two", "2026-12-10")
    add_deadline(client, course, "Three", "2026-12-11")
    add_deadline(client, course, "Four", "2026-12-11")

    overloads = [
        warning for warning in warnings(client) if warning["type"] == "overload"
    ]
    assert len(overloads) == 1
    assert overloads[0]["date"] == "2026-12-10"
    assert len(overloads[0]["tasks"]) == 4
    assert overloads[0]["message"] == (
        "4 deadlines between 2026-12-10 and 2026-12-11"
    )


def test_three_deadlines_in_two_days_is_acceptable(client, course):
    add_deadline(client, course, "One", "2026-12-10")
    add_deadline(client, course, "Two", "2026-12-10")
    add_deadline(client, course, "Three", "2026-12-11")

    assert warnings(client) == []


def test_four_deadlines_over_four_days_is_acceptable(client, course):
    for index, day in enumerate(
        ("2026-12-10", "2026-12-11", "2026-12-12", "2026-12-13")
    ):
        add_deadline(client, course, f"Task {index}", day)

    assert warnings(client) == []


def test_completed_deadlines_do_not_count_towards_overload(client, course):
    first = add_deadline(client, course, "One", "2026-12-10")
    add_deadline(client, course, "Two", "2026-12-10")
    add_deadline(client, course, "Three", "2026-12-11")
    add_deadline(client, course, "Four", "2026-12-11")
    client.patch(f"/api/tasks/{first['id']}", json={"completed": True})

    assert warnings(client) == []


def test_warnings_are_sorted_by_date(client, course):
    add_deadline(client, course, "Late A", "2026-12-20", "exam")
    add_deadline(client, course, "Late B", "2026-12-20", "exam")
    add_deadline(client, course, "Early A", "2026-12-05", "exam")
    add_deadline(client, course, "Early B", "2026-12-05", "exam")

    result = warnings(client)
    assert [warning["date"] for warning in result] == ["2026-12-05", "2026-12-20"]


def add_clash_and_overload(client, course):
    add_deadline(client, course, "DB final", "2026-12-10", "exam")
    add_deadline(client, course, "Algorithms final", "2026-12-10", "exam")
    add_deadline(client, course, "Essay", "2026-12-11")
    add_deadline(client, course, "Lab report", "2026-12-11")


def test_filter_exam_clash_returns_only_clashes(client, course):
    add_clash_and_overload(client, course)

    response = client.get("/api/warnings", params={"type": "exam_clash"})
    assert response.status_code == 200
    result = response.json()["warnings"]
    assert len(result) == 1
    assert result[0]["type"] == "exam_clash"


def test_filter_overload_returns_only_overloads(client, course):
    add_clash_and_overload(client, course)

    response = client.get("/api/warnings", params={"type": "overload"})
    assert response.status_code == 200
    result = response.json()["warnings"]
    assert len(result) == 1
    assert result[0]["type"] == "overload"


def test_unknown_warning_type_returns_422(client, course):
    response = client.get("/api/warnings", params={"type": "banana"})
    assert response.status_code == 422


def test_no_type_returns_all_warnings_sorted(client, course):
    add_clash_and_overload(client, course)

    result = warnings(client)
    assert [(warning["date"], warning["type"]) for warning in result] == [
        ("2026-12-10", "exam_clash"),
        ("2026-12-10", "overload"),
    ]
