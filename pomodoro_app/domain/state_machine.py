from pomodoro_app.domain.models import TimerState, TimerStatus


def start(state: TimerState) -> TimerState:
    if state.status not in {TimerStatus.IDLE, TimerStatus.PAUSED, TimerStatus.COMPLETED}:
        raise ValueError("start is not allowed from current state")
    return TimerState(
        mode=state.mode,
        status=TimerStatus.RUNNING,
        duration_sec=state.duration_sec,
        remaining_sec=state.remaining_sec,
        started_at=state.started_at,
        paused_at=None,
        completed_pomodoros=state.completed_pomodoros,
        focus_total_sec=state.focus_total_sec,
    )


def pause(state: TimerState) -> TimerState:
    if state.status != TimerStatus.RUNNING:
        raise ValueError("pause is only allowed from running")
    return TimerState(
        mode=state.mode,
        status=TimerStatus.PAUSED,
        duration_sec=state.duration_sec,
        remaining_sec=state.remaining_sec,
        started_at=state.started_at,
        paused_at=state.paused_at,
        completed_pomodoros=state.completed_pomodoros,
        focus_total_sec=state.focus_total_sec,
    )
