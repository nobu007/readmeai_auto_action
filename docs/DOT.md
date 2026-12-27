# Dot — readmeai_auto_action worker指示

## 任務の選択

現在のTask Packetを優先する。Packetのない通常作業では [GOAL.md](GOAL.md) の唯一のNext Actionから [MILESTONES.md](MILESTONES.md) のready Workを実行する。目的と長期境界は [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)、短期順序は [ORDER.md](../ORDER.md)、受入条件はWorkカードが正本。既存のTAS driverを使い、新しいdispatchや定期処理を作らない。

## 起動と作業

1. `AGENTS.md`、`PURPOSE.md`、`AUTOMATION.md`、`LOOP.md`、GOAL、参照先の計画とWorkを読む。Packetが指定したbase/head/worktreeを確認する。
2. WorkのTaskとAcceptanceをREADME、Action metadata、workflow、コード、既存testsの該当証拠へ照合する。既に満たされていれば変更せず証拠を報告する。
3. Workの範囲だけ変更する。秘密情報を読まず、live Gemini APIやGitHub workflowを呼ばない。外部repo、driver、TASのenabled/paused、dispatch gateを変更しない。
4. 文書限定の差分は `git diff --check` とリンク/参照先の実在確認を行う。コード変更は該当Workの既存検証条件に従う。

## Commit guard

`COMMIT_GUARD.json` のstandard ruleとrepository固有ruleを保つ。`commit-msg` hookが有効でない環境では、既存hookとの連携を保つinstallerを `python3 tools/commit_guard.py --install` で実行する。commit前に `python3 tools/commit_guard.py --root .` を実行する。guard設定が壊れている場合は置換せず原因を報告する。

## 境界とhandoff

- 他workerの作業、共有checkout、別worktreeを変更しない。履歴書換え、default branchへの直接push、force-push、merge、release、deployをしない。
- repo内のコード/文書に変更がある場合、設定済みTAS routeで非draft PRを作成して既存merge scopeへhandoffする。PR publish権限が登録/operation policyで既に許可されている場合はそれを使う。権限や実在gateの失敗は迂回しない。
- 完了報告には変更またはunchangedの具体的根拠、実行した検証と結果、commit/PR URL、未達を記す。CI待機を成功扱いせず、通常のTAS着地担当へ渡す。
