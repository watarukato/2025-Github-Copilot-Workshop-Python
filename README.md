# Pomodoro Timer Web App

`architecture.md` の設計方針に沿って、Flaskベースのレイヤード構成へ整理したプロジェクトです。

## ディレクトリ構成

```text
.
├─ app.py
├─ architecture.md
├─ features.md
├─ plan.md
├─ requirements.txt
├─ pomodoro_app/
│  ├─ __init__.py
│  ├─ config.py
│  ├─ presentation/
│  │  ├─ routes.py
│  │  ├─ templates/
│  │  │  └─ index.html
│  │  └─ static/
│  │     ├─ css/
│  │     │  └─ style.css
│  │     └─ js/
│  │        ├─ api.js
│  │        └─ timer.js
│  ├─ application/
│  │  ├─ dto.py
│  │  └─ use_cases.py
│  ├─ domain/
│  │  ├─ models.py
│  │  ├─ state_machine.py
│  │  └─ services.py
│  └─ infrastructure/
│     ├─ repository.py
│     ├─ in_memory_repository.py
│     ├─ sqlite_repository.py
│     ├─ clock.py
│     ├─ system_clock.py
│     └─ fake_clock.py
├─ tests/
│  ├─ unit/
│  │  └─ test_use_cases.py
│  ├─ integration/
│  │  └─ test_api.py
│  └─ contract/
│     └─ test_repository_contract.py
└─ legacy/
	├─ deliverManager.py
	├─ main.py
	└─ point.py
```

## 使い方

```bash
pip install -r requirements.txt
python app.py
```

テスト実行:

```bash
pytest -q
```
