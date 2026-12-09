from models import Course, Task

# In-memory stores for the walking skeleton. SQLite persistence is the first
# post-v1.1 item; the lists are the seam that a database will replace.
courses_db: list[Course] = []
tasks_db: list[Task] = []

# Monotonic counters: within one run a deleted id is not handed out again.
# They live in memory, so they restart at 0 when the process restarts.
_course_id_counter = 0
_task_id_counter = 0


def next_course_id() -> int:
    """Return the next unused course id."""
    global _course_id_counter
    _course_id_counter += 1
    return _course_id_counter


def next_task_id() -> int:
    """Return the next unused task id."""
    global _task_id_counter
    _task_id_counter += 1
    return _task_id_counter


def reset_stores() -> None:
    """Empty both stores and restart the id counters."""
    global _course_id_counter, _task_id_counter
    courses_db.clear()
    tasks_db.clear()
    _course_id_counter = 0
    _task_id_counter = 0
