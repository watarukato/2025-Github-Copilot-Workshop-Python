# GitHub Copilot Workshop 進捗メモ（2026-04-17）

- 対象ワークショップ: https://moulongzhang.github.io/2026-Github-Copilot-Workshop/github-copilot-workshop/
- 本日の到達点: **タスク9まで完了**（ユーザー申告）

## 今日やったこと

1. プロジェクト構成をアーキテクチャ準拠に整理
- `architecture.md` のレイヤー構成（Presentation / Application / Domain / Infrastructure）に沿ってディレクトリを再編成
- `pomodoro_app/` 配下に層別の初期ファイルを作成
- `tests/` 配下に unit / integration / contract を配置
- 既存の非対象コードは `legacy/` に移動して保全

2. Flaskアプリの土台を構築
- `create_app` を持つアプリファクトリ構成を追加
- `app.py` から起動できる状態を整備
- `requirements.txt` を追加

3. Phase 1（UIモック再現）を実装
- 静的なポモドーロUIを実装（タイトル、モード表示、円形プログレス、操作ボタン、今日の進捗）
- `pomodoro.png` の見た目に寄せたスタイルを `style.css` に実装
- モバイル表示も崩れないようレスポンシブ対応を追加

4. UIテキスト修正
- タイトルを `ポモドーロタイマー` から `Pomodoro Timer` に変更

5. ブラウザ確認と不具合修正
- ローカル起動してブラウザ確認を実施
- 静的ファイル 404 を解消（Blueprint の静的配信設定を調整）

6. テスト整備
- 既存テストに加え、ユニットテストを拡充
  - `test_state_machine.py`
  - `test_services.py`
- 実行結果: **10 passed**

7. Copilot向け指示ファイルを追加
- `.github/copilot-instructions.md` を作成
- 参照すべき重要ファイル（`pomodoro.png`, `architecture.md`, `features.md`, `plan.md`）を明記

8. コミット
- `5fccbdc` feat: scaffold pomodoro architecture and phase1 UI
- `cf90612` chore: track copied pomodoro mock image

## 現在の状態

- ブランチ: `feature/pomodoro`
- ワーキングツリー: clean（未コミット変更なし）
- 主要成果:
  - アーキテクチャの土台完成
  - UIモックの静的再現完了
  - テストの最低限カバレッジ確保

## 次回の候補（メモ）

- Phase 2: クライアントタイマーの動作実装（開始/一時停止/再開/リセット）
- 円形プログレスと残り時間の連動
- 状態遷移ルールの本格適用と関連テスト追加
