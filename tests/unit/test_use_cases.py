from pomodoro_app.application.use_cases import complete_work_session
from pomodoro_app.infrastructure.in_memory_repository import InMemoryRepository


def test_complete_work_session_updates_stats():
    repo = InMemoryRepository()

    result = complete_work_session(repo, 1500)

    assert result.completed_count == 1
    assert result.focus_total_sec == 1500
