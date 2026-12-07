from typing import Literal, Optional

from fastapi import APIRouter, HTTPException, Query, Response

from models import Task, TaskCreate, TaskType, TaskUpdate
from store import courses_db, tasks_db

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


def _next_task_id() -> int:
    """Return an id that no current task uses."""
    return max((task.id for task in tasks_db), default=0) + 1


def _task_index(task_id: int) -> int:
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            return index
    raise HTTPException(status_code=404, detail="Task not found")


def _require_course(course_id: int) -> None:
    if not any(course.id == course_id for course in courses_db):
        raise HTTPException(status_code=404, detail="Course not found")


@router.post("", response_model=Task, status_code=201)
def add_task(task: TaskCreate) -> Task:
    _require_course(task.course_id)

    new_task = Task(id=_next_task_id(), **task.model_dump())
    tasks_db.append(new_task)
    return new_task


@router.get("", response_model=list[Task])
def get_tasks(
    course_id: Optional[int] = Query(default=None),
    task_type: Optional[TaskType] = Query(default=None, alias="type"),
    completed: Optional[bool] = Query(default=None),
    sort: Optional[Literal["due_date", "effort", "title"]] = Query(default=None),
) -> list[Task]:
    results = [
        task
        for task in tasks_db
        if (course_id is None or task.course_id == course_id)
        and (task_type is None or task.type == task_type)
        and (completed is None or task.completed == completed)
    ]
    if sort == "due_date":
        results = sorted(results, key=lambda t: t.due_date)
    elif sort == "effort":
        results = sorted(results, key=lambda t: t.effort_hours, reverse=True)
    elif sort == "title":
        results = sorted(results, key=lambda t: t.title.lower())
    return results


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int) -> Task:
    return tasks_db[_task_index(task_id)]


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, changes: TaskUpdate) -> Task:
    index = _task_index(task_id)
    data = changes.model_dump(exclude_unset=True)

    if "course_id" in data:
        _require_course(data["course_id"])

    updated = tasks_db[index].model_copy(update=data)
    tasks_db[index] = updated
    return updated


@router.delete("/{task_id}", status_code=204, response_class=Response)
def delete_task(task_id: int) -> Response:
    tasks_db.pop(_task_index(task_id))
    return Response(status_code=204)
