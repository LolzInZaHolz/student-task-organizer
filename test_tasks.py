def add_task(client, course, **overrides):
    payload = {
        "course_id": course["id"],
        "title": "Database coursework",
        "type": "assignment",
        "due_date": "2026-12-10",
        "effort_hours": 4.0,
    }
    payload.update(overrides)
    return client.post("/api/tasks", json=payload)


def test_add_assignment(client, course):
    response = add_task(client, course)
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["course_id"] == course["id"]
    assert body["title"] == "Database coursework"
    assert body["type"] == "assignment"
    assert body["due_date"] == "2026-12-10"
    assert body["effort_hours"] == 4.0
    assert body["completed"] is False


def test_add_exam(client, course):
    response = add_task(
        client,
        course,
        title="DB final",
        type="exam",
        effort_hours=2.0,
    )
    assert response.status_code == 201
    assert response.json()["type"] == "exam"


def test_task_requires_an_existing_course(client):
    response = client.post(
        "/api/tasks",
        json={
            "course_id": 999,
            "title": "Ghost task",
            "due_date": "2026-12-10",
            "effort_hours": 1.0,
        },
    )
    assert response.status_code == 404


def test_effort_must_be_positive(client, course):
    assert add_task(client, course, effort_hours=0).status_code == 422
    assert add_task(client, course, effort_hours=-1).status_code == 422


def test_title_cannot_be_blank(client, course):
    assert add_task(client, course, title="   ").status_code == 422


def test_due_date_must_be_iso(client, course):
    assert add_task(client, course, due_date="next friday").status_code == 422


def test_list_tasks_and_filters(client, course):
    add_task(client, course, title="Essay")
    add_task(client, course, title="Final", type="exam")

    other = client.post("/api/courses", json={"name": "Algorithms"}).json()
    add_task(client, course=other, title="Problem set")

    assert len(client.get("/api/tasks").json()) == 3

    exams = client.get("/api/tasks?type=exam").json()
    assert [task["title"] for task in exams] == ["Final"]

    mine = client.get(f"/api/tasks?course_id={course['id']}").json()
    assert len(mine) == 2


def test_list_filters_completed(client, course):
    task = add_task(client, course).json()
    client.patch(f"/api/tasks/{task['id']}", json={"completed": True})

    done = client.get("/api/tasks?completed=true").json()
    assert len(done) == 1
    assert client.get("/api/tasks?completed=false").json() == []


def test_get_task_by_id(client, course):
    task = add_task(client, course).json()
    response = client.get(f"/api/tasks/{task['id']}")
    assert response.status_code == 200
    assert response.json() == task


def test_get_missing_task(client):
    assert client.get("/api/tasks/999").status_code == 404


def test_patch_effort_and_completion(client, course):
    task = add_task(client, course).json()

    response = client.patch(
        f"/api/tasks/{task['id']}",
        json={"effort_hours": 2.5, "completed": True},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["effort_hours"] == 2.5
    assert body["completed"] is True
    assert body["title"] == task["title"]


def test_patch_can_move_a_task_to_another_course(client, course):
    task = add_task(client, course).json()
    other = client.post("/api/courses", json={"name": "Algorithms"}).json()

    response = client.patch(
        f"/api/tasks/{task['id']}",
        json={"course_id": other["id"]},
    )
    assert response.status_code == 200
    assert response.json()["course_id"] == other["id"]


def test_patch_rejects_unknown_course(client, course):
    task = add_task(client, course).json()
    response = client.patch(f"/api/tasks/{task['id']}", json={"course_id": 999})
    assert response.status_code == 404


def test_patch_rejects_blank_title(client, course):
    task = add_task(client, course).json()
    response = client.patch(f"/api/tasks/{task['id']}", json={"title": "  "})
    assert response.status_code == 422


def test_patch_rejects_explicit_nulls(client, course):
    task = add_task(client, course).json()

    for field in ("title", "type", "due_date", "effort_hours", "course_id"):
        response = client.patch(f"/api/tasks/{task['id']}", json={field: None})
        assert response.status_code == 422, field

    # The stored task is untouched and the warning rules still work.
    assert client.get(f"/api/tasks/{task['id']}").json() == task
    assert client.get("/api/warnings").status_code == 200


def test_patch_missing_task(client):
    response = client.patch("/api/tasks/999", json={"completed": True})
    assert response.status_code == 404


def test_deleting_the_highest_task_does_not_free_its_id(client, course):
    add_task(client, course, title="First")
    last = add_task(client, course, title="Second").json()
    assert client.delete(f"/api/tasks/{last['id']}").status_code == 204

    replacement = add_task(client, course, title="Third").json()
    assert replacement["id"] > last["id"]


def test_delete_task(client, course):
    task = add_task(client, course).json()

    assert client.delete(f"/api/tasks/{task['id']}").status_code == 204
    assert client.get(f"/api/tasks/{task['id']}").status_code == 404
    assert client.get("/api/tasks").json() == []


def test_delete_missing_task(client):
    assert client.delete("/api/tasks/999").status_code == 404


def test_sort_by_due_date_earliest_first(client, course):
    add_task(client, course, title="Later", due_date="2026-12-15", effort_hours=1.0)
    add_task(client, course, title="Sooner", due_date="2026-12-10", effort_hours=2.0)
    add_task(client, course, title="Now", due_date="2026-12-12", effort_hours=3.0)

    body = client.get("/api/tasks?sort=due_date").json()
    assert len(body) == 3
    assert body[0]["title"] == "Sooner"
    assert body[1]["title"] == "Now"
    assert body[2]["title"] == "Later"


def test_sort_by_effort_highest_first(client, course):
    add_task(client, course, title="Small", due_date="2026-12-15", effort_hours=1.0)
    add_task(client, course, title="Huge", due_date="2026-12-10", effort_hours=5.0)
    add_task(client, course, title="Medium", due_date="2026-12-12", effort_hours=3.0)

    body = client.get("/api/tasks?sort=effort").json()
    assert len(body) == 3
    assert body[0]["title"] == "Huge"
    assert body[1]["title"] == "Medium"
    assert body[2]["title"] == "Small"


def test_sort_by_title_case_insensitive(client, course):
    add_task(client, course, title="banana", due_date="2026-12-15", effort_hours=1.0)
    add_task(client, course, title="Apple", due_date="2026-12-10", effort_hours=2.0)
    add_task(client, course, title="Cherry", due_date="2026-12-12", effort_hours=3.0)

    body = client.get("/api/tasks?sort=title").json()
    assert len(body) == 3
    assert body[0]["title"] == "Apple"
    assert body[1]["title"] == "banana"
    assert body[2]["title"] == "Cherry"


def test_no_sort_keeps_insertion_order(client, course):
    add_task(client, course, title="First", due_date="2026-12-15", effort_hours=1.0)
    add_task(client, course, title="Second", due_date="2026-12-10", effort_hours=2.0)

    body = client.get("/api/tasks").json()
    titles = [t["title"] for t in body]
    assert titles == ["First", "Second"]


def test_unknown_sort_returns_422(client, course):
    r = client.get("/api/tasks?sort=banana")
    assert r.status_code == 422
