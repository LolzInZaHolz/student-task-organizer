from datetime import date, timedelta
from typing import Optional

from fastapi import APIRouter, Query
from pydantic import BaseModel

from models import Task
from store import courses_db, tasks_db

router = APIRouter(prefix="/api/calendar", tags=["calendar"])


class CalendarTask(Task):
    course_name: str
    course_color: Optional[str] = None


class CalendarDay(BaseModel):
    date: date
    weekday: str
    tasks: list[CalendarTask]
    effort_hours: float


class WeekView(BaseModel):
    start: date
    end: date
    total_effort_hours: float
    days: list[CalendarDay]


def _week_start(value: Optional[date]) -> date:
    """Return the Monday of the week containing ``value`` (today by default)."""
    day = value or date.today()
    return day - timedelta(days=day.weekday())


def _calendar_task(task: Task) -> CalendarTask:
    course = next(
        (course for course in courses_db if course.id == task.course_id),
        None,
    )
    return CalendarTask(
        **task.model_dump(),
        course_name=course.name if course else "Unknown course",
        course_color=course.color if course else None,
    )


@router.get("/week", response_model=WeekView)
def get_week(start: Optional[date] = Query(default=None)) -> WeekView:
    first_day = _week_start(start)
    days = []

    for offset in range(7):
        day = first_day + timedelta(days=offset)
        day_tasks = [
            _calendar_task(task) for task in tasks_db if task.due_date == day
        ]
        days.append(
            CalendarDay(
                date=day,
                weekday=day.strftime("%A"),
                tasks=day_tasks,
                effort_hours=sum(task.effort_hours for task in day_tasks),
            )
        )

    return WeekView(
        start=first_day,
        end=first_day + timedelta(days=6),
        total_effort_hours=sum(day.effort_hours for day in days),
        days=days,
    )
