from flask import Blueprint, current_app, jsonify, render_template, request

from pomodoro_app.application.dto import SessionConfigDTO, TodayStatsDTO
from pomodoro_app.application.use_cases import complete_work_session

bp = Blueprint(
    "presentation",
    __name__,
    template_folder="templates",
    static_folder="static",
    static_url_path="/assets",
)


@bp.get("/")
def index():
    return render_template("index.html")


@bp.get("/api/settings")
def get_settings():
    dto = SessionConfigDTO(
        work_sec=current_app.config["WORK_SEC"],
        short_break_sec=current_app.config["SHORT_BREAK_SEC"],
        long_break_sec=current_app.config["LONG_BREAK_SEC"],
        long_break_interval=current_app.config["LONG_BREAK_INTERVAL"],
    )
    return jsonify(dto.to_dict())


@bp.put("/api/settings")
def update_settings():
    payload = request.get_json(silent=True) or {}

    required_keys = [
        "work_sec",
        "short_break_sec",
        "long_break_sec",
        "long_break_interval",
    ]

    missing = [k for k in required_keys if k not in payload]
    if missing:
        return jsonify({"message": f"missing fields: {', '.join(missing)}"}), 400

    try:
        work_sec = int(payload["work_sec"])
        short_break_sec = int(payload["short_break_sec"])
        long_break_sec = int(payload["long_break_sec"])
        long_break_interval = int(payload["long_break_interval"])
    except (TypeError, ValueError):
        return jsonify({"message": "all settings must be integers"}), 400

    if min(work_sec, short_break_sec, long_break_sec, long_break_interval) <= 0:
        return jsonify({"message": "all settings must be positive values"}), 400

    current_app.config.update(
        {
            "WORK_SEC": work_sec,
            "SHORT_BREAK_SEC": short_break_sec,
            "LONG_BREAK_SEC": long_break_sec,
            "LONG_BREAK_INTERVAL": long_break_interval,
        }
    )

    return jsonify({"message": "settings updated"}), 200


@bp.get("/api/stats/today")
def get_today_stats():
    repository = current_app.extensions["repository"]
    stats = repository.get_today_stats()
    dto = TodayStatsDTO(
        completed_count=stats.completed_count,
        focus_total_sec=stats.focus_total_sec,
    )
    return jsonify(dto.to_dict())


@bp.post("/api/sessions/complete")
def post_session_complete():
    repository = current_app.extensions["repository"]
    complete_work_session(repository, current_app.config["WORK_SEC"])
    return jsonify({"message": "session completed"}), 201
