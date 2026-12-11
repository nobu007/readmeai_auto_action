# readmeai_auto_action — マイルストーンと小作業

<!-- BEGIN: GENERATED -->

計画基準: 2026-12-12 / `3966114540bb0f6bda370e9ea3211725a9ef2632`。
長期方針: [GOAL_PLAN.md](GOAL_PLAN.md)。実装・受入正本: `README.md`, `action.yml`, `.github/workflows/test.yml`。
専任ワーカー: [DOT.md](DOT.md)。
状態は基準時点の静的観測。実行時に最新main/PR/runを再確認する。

## 構造と実行する範囲

本repoはREADME翻訳用GitHub Actionを所有する。今回のWorkはREADME Project Indexのworkflow行だけを扱う。Actionコード、外部repo、Gemini、認証情報、workflow設定、他repo、TASの実行状態は変更しない。既存driverはTASであり、本書は新しいcron/daemon/通知を導入しない。

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|RAA-PLAN-README-TRANSLATION|[GOAL_PLAN.md](GOAL_PLAN.md) — Action利用者が公開入力と動作を正しく把握できる状態|RAA-W-README-WORKFLOW-LINK|

## マイルストーン

|ID|利用者が得る能力・成果|対象WP|完了ゲート|標準作業枠|
|---|---|---|---|---|
|RAA-MS-DOC-ACCURACY|READMEのworkflow案内が実在し、用途を正確に説明する|RAA-W-README-WORKFLOW-LINK|README参照先がtracked `.github/workflows/test.yml` に解決し、説明がpush/PR時のテストと一致する|約20分|

依存: `RAA-W-README-WORKFLOW-LINK` は `README.md`、`action.yml`、`.github/workflows/test.yml` の静的確認だけで開始できる。独立並列Workなし。外部待ち・live実行なし。

## 作業カード

### Work RAA-W-README-WORKFLOW-LINK
Status: ready
Task: README.md Project Indexのworkflow行だけを、tracked `.github/workflows/test.yml` への有効なrepo内リンクに直し、同YAMLに記されたpush/mainとpull_request時のテスト用途を説明する。Plan Ref: RAA-PLAN-README-TRANSLATION
Acceptance: 対象行のリンクがtracked `.github/workflows/test.yml` に解決し、`.github/workflows/dd` とdeployment/releaseの主張が残らず、記述がworkflowのtriggerと実際の内容に一致する。

## Workの範囲と確認

- **主旨**: 現在の索引は不存在の `.github/workflows/dd` をリンクし、deployment workflowと誤記している。実ファイルは `.github/workflows/test.yml`。
- **ゴール・成果物**: `README.md` の該当workflow行が実在ファイルとその役割を正確に案内する。
- **入力・対象**: `README.md` のProject Index内 `.github/workflows` 行、`.github/workflows/test.yml`。
- **作業**: 最新mainとの差分と対象行を確認し、リンク先と説明だけを最小修正する。
- **必要検証・証拠**: 変更した行を読み直す。リンク先が存在しGit管理対象であることを確認し、`git diff --check`を実行する。文書のみの差分なら製品suiteは実行しない。
- **依存・着手条件**: なし。現HEADのREADMEとworkflowで不一致を確認済み。最新mainで同じ不一致が残ることを起動時に確認する。
- **担当・変更範囲**: 現在のTAS Task Packetで指定されたworker。write scopeはREADMEの該当行だけ。通常のrepo `LOOP.md` とTask Packetの権限/配達条件を守る。
- **待ち・失敗・再開**: 対象が先行修正済みなら差分を作らず、現行証拠を報告。workflowの意味が変わり説明を確定できない場合は該当Workだけwaitingにし、観測事実と解除条件を残す。
- **条件付き不要の判定**: 起動時にREADMEのworkflow行が既に実在pathと用途に一致していればnot_needed。単なる文言の好みは不要判定にしない。

## 完了と再計画

- `RAA-W-README-WORKFLOW-LINK` はAcceptanceと必要証拠が成立した場合だけdone。Task Packetとrepoの既存配達gateを満たす。
- Done後は計画scopeの他の証拠が変化した場合だけ次の具体的Workを選ぶ。live受入やコード修正を本Workに混ぜない。
- runtime進捗・raw証拠は既存のTAS task/run/PRに置く。新規台帳を作らない。
- 現在の実行波の終了条件: この1件の受入または、条件付き不要の判定を根拠付きで報告すること。これはrepo全体のlive受入を意味しない。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
