from pomodoro_app.domain.models import TodayStats
from pomodoro_app.infrastructure.in_memory_repository import InMemoryRepository


def test_in_memory_repository_contract():
    repo = InMemoryRepository()

    before = repo.get_today_stats()
    assert before == TodayStats(completed_count=0, focus_total_sec=0)

    repo.save_today_stats(TodayStats(completed_count=2, focus_total_sec=3000))
    after = repo.get_today_stats()

    assert after.completed_count == 2
    assert after.focus_total_sec == 3000
