from pomodoro_app.domain.models import TodayStats
from pomodoro_app.infrastructure.repository import Repository


def complete_work_session(repository: Repository, work_sec: int) -> TodayStats:
    stats = repository.get_today_stats()
    updated = TodayStats(
        completed_count=stats.completed_count + 1,
        focus_total_sec=stats.focus_total_sec + work_sec,
    )
    repository.save_today_stats(updated)
    return updated
