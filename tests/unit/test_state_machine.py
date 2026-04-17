import pytest

from pomodoro_app.domain.models import TimerMode, TimerState, TimerStatus
from pomodoro_app.domain.state_machine import pause, start


def _make_state(status: TimerStatus) -> TimerState:
    return TimerState(
        mode=TimerMode.WORK,
        status=status,
        duration_sec=1500,
        remaining_sec=1200,
        completed_pomodoros=2,
        focus_total_sec=3000,
    )


def test_start_allows_idle_paused_completed():
    for status in (TimerStatus.IDLE, TimerStatus.PAUSED, TimerStatus.COMPLETED):
        state = _make_state(status)

        next_state = start(state)

        assert next_state.status == TimerStatus.RUNNING
        assert next_state.mode == TimerMode.WORK
        assert next_state.remaining_sec == 1200
        assert next_state.paused_at is None


def test_start_rejects_running():
    state = _make_state(TimerStatus.RUNNING)

    with pytest.raises(ValueError, match="start is not allowed"):
        start(state)


def test_pause_allows_running():
    state = _make_state(TimerStatus.RUNNING)

    next_state = pause(state)

    assert next_state.status == TimerStatus.PAUSED
    assert next_state.mode == TimerMode.WORK
    assert next_state.remaining_sec == 1200


def test_pause_rejects_non_running():
    for status in (TimerStatus.IDLE, TimerStatus.PAUSED, TimerStatus.COMPLETED):
        state = _make_state(status)
        with pytest.raises(ValueError, match="pause is only allowed"):
            pause(state)
