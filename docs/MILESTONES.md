# readmeai_auto_action — マイルストーンとWork

長期成果: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。短期順序: [ORDER.md](../ORDER.md)。現在の入口: [GOAL.md](GOAL.md)。実行条件: [DOT.md](DOT.md)。

## 範囲

本repoはREADME翻訳用GitHub Actionを所有する。以下のWorkはREADME Project Indexのworkflow案内だけを扱う。Actionコード、workflow設定、外部repo/API、認証情報、TASの実行状態は変更しない。既存driverはTAS。

## Planとマイルストーン

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|RAA-PLAN-README-TRANSLATION|Action利用者が公開入力と実際の動作を正しく把握できる状態|RAA-W-README-WORKFLOW-LINK|

|Milestone ID|成果|完了条件|Work|
|---|---|---|---|
|RAA-MS-DOC-ACCURACY|READMEがworkflow用途を正しく案内する|リンク先がtracked `.github/workflows/test.yml` であり、説明がそのtriggerとtest jobに一致する|RAA-W-README-WORKFLOW-LINK|

## 作業

### Work RAA-W-README-WORKFLOW-LINK
Status: ready
Task: README.md Project Indexのworkflow項目をtracked `.github/workflows/test.yml` への有効なrepo内リンクにし、push/mainとpull_requestでテストする用途を説明する。
Acceptance: 項目のリンクがtracked `.github/workflows/test.yml` に解決し、`dd`/deployment/releaseの主張がなく、記述がworkflowのtriggerとtest jobに一致する。

## 検証と終了

- READMEの対象項目とworkflow YAMLを照合し、リンク先の存在とGit追跡を確認する。文書だけの変更では `git diff --check` を行い、製品suite/buildは実行しない。
- Workが完了したら、その受入証拠を残してGOALのNext Actionを更新する。次のWorkは計画scopeの新証拠がある場合だけ選ぶ。
- runtime証拠は既存TAS task/run/PRに置き、新しい台帳を作らない。外部待ちを完了扱いにしない。
