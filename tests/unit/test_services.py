from pomodoro_app.domain.models import TodayStats
from pomodoro_app.domain.services import add_focus


def test_add_focus_increments_completed_count_and_focus_seconds():
    stats = TodayStats(completed_count=3, focus_total_sec=5400)

    updated = add_focus(stats, work_sec=1500)

    assert updated.completed_count == 4
    assert updated.focus_total_sec == 6900


def test_add_focus_with_zero_seconds_keeps_focus_total_and_increments_count():
    stats = TodayStats(completed_count=1, focus_total_sec=1200)

    updated = add_focus(stats, work_sec=0)

    assert updated.completed_count == 2
    assert updated.focus_total_sec == 1200
