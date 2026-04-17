from typing import Protocol

from pomodoro_app.domain.models import TodayStats


class Repository(Protocol):
    def get_today_stats(self) -> TodayStats:
        ...

    def save_today_stats(self, stats: TodayStats) -> None:
        ...
