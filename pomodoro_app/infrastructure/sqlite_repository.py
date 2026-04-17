from pomodoro_app.domain.models import TodayStats


class SQLiteRepository:
    """Placeholder for future SQLite implementation."""

    def get_today_stats(self) -> TodayStats:
        raise NotImplementedError

    def save_today_stats(self, stats: TodayStats) -> None:
        raise NotImplementedError
