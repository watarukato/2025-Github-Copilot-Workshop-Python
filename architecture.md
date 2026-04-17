# Pomodoro Timer Web App Architecture

## 1. 目的
このドキュメントは、ポモドーロタイマーWebアプリの実装方針を定義する。

- UIモックに沿った1ページアプリを実現する
- Flaskをバックエンドに採用し、将来拡張しやすい構造にする
- ユニットテストしやすい設計を優先する
- パフォーマンス、可読性、保守性、セキュリティを両立する

## 2. 設計原則

- 関心の分離: 表示、アプリケーションロジック、ドメイン、永続化を分離する
- 依存性注入: 時刻取得、保存処理、通知処理などの外部依存を差し替え可能にする
- ドメイン純粋性: 状態遷移は副作用のないロジックとして実装する
- 明示的状態管理: TimerStateを定義し、許可された遷移のみ扱う
- 小さく始めて拡張: 最初はローカル動作中心、後からAPI/DB拡張可能にする

## 3. 全体アーキテクチャ

### 3.1 レイヤー構成

1. Presentation Layer
- Flaskテンプレートで初期HTMLを配信
- フロントエンド(JavaScript)でタイマー進行、円形プログレス、UI状態反映
- CSS変数でデザインルールを管理

2. Application Layer
- ユースケース: start, pause, resume, reset, complete, next_session
- ドメインロジックと永続化処理の調停
- APIレスポンス用DTOを組み立てる

3. Domain Layer
- エンティティ: TimerState, SessionConfig, TodayStats
- ルール: 作業/休憩遷移、長休憩挿入、完了数と集中時間の集計
- 副作用を持たない純粋ロジックを優先

4. Infrastructure Layer
- Repository実装(SQLite, InMemory)
- Clock実装(SystemClock, FakeClock)
- 通知実装(必要時)

### 3.2 実行モデル

- タイマー進行はクライアント主導
- 残り時間は `started_at + duration - now` で再計算する
- 毎秒サーバー同期はしない(軽量化)
- リロード時はLocalStorageまたはAPIから状態復元

## 4. 推奨ディレクトリ構成

```text
.
├─ app.py
├─ architecture.md
├─ requirements.txt
├─ pomodoro_app/
│  ├─ __init__.py                  # create_app を提供
│  ├─ presentation/
│  │  ├─ routes.py                 # Flaskルート
│  │  ├─ templates/
│  │  │  └─ index.html
│  │  └─ static/
│  │     ├─ css/
│  │     │  └─ style.css
│  │     └─ js/
│  │        ├─ timer.js
│  │        └─ api.js
│  ├─ application/
│  │  ├─ use_cases.py
│  │  └─ dto.py
│  ├─ domain/
│  │  ├─ models.py
│  │  ├─ state_machine.py
│  │  └─ services.py
│  ├─ infrastructure/
│  │  ├─ repository.py             # インターフェース
│  │  ├─ sqlite_repository.py
│  │  ├─ in_memory_repository.py
│  │  ├─ clock.py                  # Clockインターフェース
│  │  ├─ system_clock.py
│  │  └─ fake_clock.py
│  └─ config.py
└─ tests/
   ├─ unit/
   │  ├─ test_state_machine.py
   │  ├─ test_services.py
   │  └─ test_use_cases.py
   ├─ integration/
   │  └─ test_api.py
   └─ contract/
      └─ test_repository_contract.py
```

## 5. 主要ドメインモデル

### 5.1 TimerState

- mode: `work | short_break | long_break`
- status: `idle | running | paused | completed`
- duration_sec: セッション総秒数
- remaining_sec: 残り秒数
- started_at: 開始時刻
- paused_at: 一時停止時刻
- completed_pomodoros: 本日完了した作業セッション数
- focus_total_sec: 本日の集中時間

### 5.2 SessionConfig

- work_sec
- short_break_sec
- long_break_sec
- long_break_interval

### 5.3 TodayStats

- completed_count
- focus_total_sec

## 6. 状態遷移方針

- idle -> running (開始)
- running -> paused (一時停止)
- paused -> running (再開)
- running -> completed (時間到達)
- completed -> running (次セッション開始)
- any -> idle (リセット)

不正遷移は例外またはエラー結果で扱う。

## 7. API設計(最小構成)

- `GET /` : 画面配信
- `GET /api/settings` : 設定取得
- `PUT /api/settings` : 設定更新
- `GET /api/stats/today` : 今日の進捗取得
- `POST /api/sessions/complete` : セッション完了記録

注記:
- タイマーtickの毎秒送信は行わない
- 必要最小限のAPIから開始する

## 8. フロントエンド設計

- 円形プログレスはSVGで実装し、`stroke-dashoffset` で進捗表示
- UI状態に応じてボタン文言と活性状態を切替
- デザイン値はCSS変数で管理
- 初期描画はテンプレート、動的更新はJavaScriptに集約

## 9. テスト容易性のための設計ルール

1. Clock抽象を必ず導入する
- 本番はSystemClock
- テストはFakeClock

2. ドメインロジックを純粋関数として実装する
- 入力: 現在状態 + コマンド
- 出力: 次状態 + ドメインイベント

3. Repositoryをインターフェース化する
- 単体テストはInMemoryRepository
- 結合テストでSQLiteRepositoryを検証

4. Flaskはアプリファクトリ(create_app)構成にする
- `test_config` を注入してテスト環境を分離

5. 契約テストを用意する
- 複数Repository実装が同一仕様を満たすことを保証

## 10. セキュリティと運用

- 入力バリデーションを全APIで実施
- 設定更新API等にCSRF対策を導入
- ユーザー入力や生SQLをログへ出力しない
- エラー情報は開発/本番で表示方針を分ける

## 11. 開発フェーズ

1. Phase 1: UIモック再現 (HTML/CSS/JS)
2. Phase 2: クライアントタイマー動作 (開始/停止/リセット)
3. Phase 3: LocalStorageで進捗保持
4. Phase 4: Flask API + SQLite保存
5. Phase 5: テスト拡充(単体・結合・契約)
6. Phase 6: 追加機能(通知、設定画面、分析)

## 12. このプロジェクトでの実装判断

- まずはシンプルに構築し、必要になった段階で機能を段階的に拡張する
- ただし、時間依存・永続化依存の抽象化だけは初期から入れておく
- これにより、ユニットテストの速度と信頼性を維持したまま開発できる
