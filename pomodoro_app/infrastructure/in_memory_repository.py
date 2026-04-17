from pomodoro_app.domain.models import TodayStats


class InMemoryRepository:
    def __init__(self):
        self._today_stats = TodayStats(completed_count=0, focus_total_sec=0)

    def get_today_stats(self) -> TodayStats:
        return self._today_stats

    def save_today_stats(self, stats: TodayStats) -> None:
        self._today_stats = stats
