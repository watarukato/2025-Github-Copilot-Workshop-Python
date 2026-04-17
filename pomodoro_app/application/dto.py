from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class SessionConfigDTO:
    work_sec: int
    short_break_sec: int
    long_break_sec: int
    long_break_interval: int

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class TodayStatsDTO:
    completed_count: int
    focus_total_sec: int

    def to_dict(self) -> dict:
        return asdict(self)
