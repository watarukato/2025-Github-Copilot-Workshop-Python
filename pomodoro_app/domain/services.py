from pomodoro_app.domain.models import TodayStats


def add_focus(stats: TodayStats, work_sec: int) -> TodayStats:
    return TodayStats(
        completed_count=stats.completed_count + 1,
        focus_total_sec=stats.focus_total_sec + work_sec,
    )
