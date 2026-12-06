from datetime import date, timedelta
from typing import Literal, Optional

from fastapi import APIRouter, Query
from pydantic import BaseModel

from models import Task, TaskType
from store import courses_db, tasks_db

router = APIRouter(prefix="/api/warnings", tags=["warnings"])

MAX_DEADLINES = 3
WINDOW_DAYS = 2


class WarningTask(BaseModel):
    id: int
    title: str
    course_name: str


class Warning(BaseModel):
    type: str
    date: date
    message: str
    tasks: list[WarningTask]


class WarningList(BaseModel):
    warnings: list[Warning]


def _course_name(course_id: int) -> str:
    course = next((course for course in courses_db if course.id == course_id), None)
    return course.name if course else "Unknown course"


def _warning_task(task: Task) -> WarningTask:
    return WarningTask(
        id=task.id,
        title=task.title,
        course_name=_course_name(task.course_id),
    )


def _exam_clashes() -> list[Warning]:
    exams_by_date: dict[date, list[Task]] = {}

    for task in tasks_db:
        if task.completed:
            continue
        if task.type == TaskType.exam:
            exams_by_date.setdefault(task.due_date, []).append(task)

    warnings = []
    for exam_date in sorted(exams_by_date):
        exams = exams_by_date[exam_date]
        if len(exams) < 2:
            continue

        warnings.append(
            Warning(
                type="exam_clash",
                date=exam_date,
                message=f"{len(exams)} exams on {exam_date.isoformat()}",
                tasks=[_warning_task(exam) for exam in exams],
            )
        )

    return warnings


def _overloads() -> list[Warning]:
    """Warn when a 2-day window holds more than three deadlines."""
    start_dates = sorted({task.due_date for task in tasks_db if not task.completed})
    warnings = []
    seen: set[tuple[int, ...]] = set()

    for start in start_dates:
        end = start + timedelta(days=WINDOW_DAYS - 1)
        window = [
            task
            for task in tasks_db
            if not task.completed and start <= task.due_date <= end
        ]
        if len(window) <= MAX_DEADLINES:
            continue

        key = tuple(sorted(task.id for task in window))
        if key in seen:
            continue
        seen.add(key)

        warnings.append(
            Warning(
                type="overload",
                date=start,
                message=(
                    f"{len(window)} deadlines between "
                    f"{start.isoformat()} and {end.isoformat()}"
                ),
                tasks=[_warning_task(task) for task in window],
            )
        )

    return warnings


@router.get("", response_model=WarningList)
def get_warnings(
    type: Optional[Literal["exam_clash", "overload"]] = Query(default=None),
) -> WarningList:
    warnings = _exam_clashes() + _overloads()
    if type is not None:
        warnings = [warning for warning in warnings if warning.type == type]
    warnings.sort(key=lambda warning: (warning.date, warning.type))
    return WarningList(warnings=warnings)
