from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class TimerMode(str, Enum):
    WORK = "work"
    SHORT_BREAK = "short_break"
    LONG_BREAK = "long_break"


class TimerStatus(str, Enum):
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"


@dataclass(frozen=True)
class TimerState:
    mode: TimerMode
    status: TimerStatus
    duration_sec: int
    remaining_sec: int
    started_at: datetime | None = None
    paused_at: datetime | None = None
    completed_pomodoros: int = 0
    focus_total_sec: int = 0


@dataclass(frozen=True)
class SessionConfig:
    work_sec: int
    short_break_sec: int
    long_break_sec: int
    long_break_interval: int


@dataclass(frozen=True)
class TodayStats:
    completed_count: int
    focus_total_sec: int
