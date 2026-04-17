import os


class Config:
    SECRET_KEY = os.getenv("POMODORO_SECRET_KEY", "dev-secret-key")

    WORK_SEC = 25 * 60
    SHORT_BREAK_SEC = 5 * 60
    LONG_BREAK_SEC = 15 * 60
    LONG_BREAK_INTERVAL = 4
