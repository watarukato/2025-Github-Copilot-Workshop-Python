# Copilot Instructions

このプロジェクトは、Flask を使ってポモドーロタイマーを実装するプロジェクトです。

ユーザーの指示に対して実装・修正を行う際は、必要に応じて以下の重要ファイルを参照してください。

- `pomodoro.png`: アプリケーションの UI モック
- `architecture.md`: アプリケーションのアーキテクチャドキュメント
- `features.md`: 実装する機能の一覧
- `plan.md`: 段階的な実装計画

実装方針:

- `architecture.md` のレイヤー構成（Presentation / Application / Domain / Infrastructure）を尊重する
- まずはシンプルに実装し、必要に応じて段階的に拡張する
- テストしやすさを意識し、変更時は関連テストの追加・更新を検討する

GitHub 運用ルール:

- Issue / PR / ブランチ作成などの GitHub 操作は、必ず `origin` を対象にする
- GitHub API やスクリプトで owner/repo を使う場合は、固定値を使わず `git remote get-url origin` から取得する
- 一括作成・一括更新（Issue 起票やクローズ等）の前に、対象リポジトリと件数を表示して確認する
- 破壊的な更新の前に dry-run（実行せず対象一覧のみ表示）を行う
