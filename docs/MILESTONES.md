# readmeai_auto_action — マイルストーンとWork

長期成果: [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md)。短期計画: [ORDER.md](../ORDER.md)。実行入口: [GOAL.md](GOAL.md)。専任ワーカー指示: [DOT.md](DOT.md)。

## 構造と実行範囲

本repoはREADME翻訳用GitHub Actionのmetadata、entrypoint、実装、文書、既存testsを所有する。外部API、GitHub Actionsの実行環境、利用側repo、TAS制御面はそれぞれ外部所有。現在のWorkはREADME Project Indexのworkflow行のみを変更し、`.github/workflows/test.yml` は読み取り照合に使う。Actionコード、workflow設定、認証情報、外部repo/API、TAS実行状態は変更しない。既存driverはTAS。

## Plan ID と Work ID

|Plan ID|計画ノード|Work IDs|
|---|---|---|
|`RAA-PLAN-README-TRANSLATION`|Action利用者が公開入力・README案内から実際の動作を理解できる状態|`RAA-W-README-WORKFLOW-LINK`|

各Workの `Plan Ref` は表のPlan IDを一つだけ指す。Work IDは同じ成果の継続・修正・retryで変えない。

## マイルストーン

|ID|利用者が得る成果|対象Work|完了ゲート|標準作業枠|
|---|---|---|---|---|
|`RAA-MS-DOC-ACCURACY`|READMEのworkflow案内から実在するworkflowへ移動でき、用途を誤認しない。|`RAA-W-README-WORKFLOW-LINK`|tracked `.github/workflows/test.yml` への有効なrepo内相対リンクがあり、説明が `push` to `main`、`pull_request`、`test` jobと一致し、deployment/releaseを主張しない。|約30分|

依存グラフ: `RAA-W-README-WORKFLOW-LINK` が唯一のready Work。受入済み後の計画再評価は、同じPlan ID内に新しい実装証拠または依存変化がある場合だけ行う。現在のWorkには他Workへの依存、比較、長時間run、条件付き不要判定はない。

## 作業

### Work RAA-W-README-WORKFLOW-LINK
Status: ready
Task: README.md Project Indexのworkflow行をtracked .github/workflows/test.ymlへの有効なrepo内相対リンクにし、push to mainとpull_requestでtest jobを実行する用途を説明する。
Acceptance: 変更後のworkflow行のリンクがtracked .github/workflows/test.ymlに解決し、deployment/releaseの主張がなく、triggerとtest jobの説明がworkflow YAMLに一致する。

## Work詳細: RAA-W-README-WORKFLOW-LINK

- **Plan Ref**: `RAA-PLAN-README-TRANSLATION`
- **主旨**: READMEの具体的な誤リンク・誤説明を、利用者が検証可能な案内へ直す。
- **ゴール・成果物**: README Project Indexのworkflow行1件。
- **入力・対象**: `README.md` のProject Index workflow行、tracked `.github/workflows/test.yml`。
- **作業**: 行のリンクを相対 `.github/workflows/test.yml` に直し、workflowの `push` to `main` / `pull_request` triggerと `test` jobに限定して説明する。無関係なREADME生成文は編集しない。
- **完了条件（事前AC）**: Acceptanceの各条件を満たす。従前の絶対パス `/home/jinno/git/readmeai_auto_action/blob/master/.github/workflows/dd` とdeployment/release説明が対象行から消えている。
- **必要検証・証拠**: `git ls-files --error-unmatch .github/workflows/test.yml` 成功、READMEの最終行とworkflow YAMLを直接照合、`git diff --check` 成功。docs-only差分なので製品suite/buildは実行しない。
- **依存・着手条件**: 2つの対象ファイルが同一checkoutで読めること。外部実行・API結果に依存しない。
- **担当・変更範囲**: 本repo workerが `README.md` の対象行だけを変更。workflowと外部owned面は読み取り専用。
- **待ち・失敗・再開**: 対象行またはtracked workflowがない場合はwaitingとし、該当する公開版sourceを確認できた時に同じWork IDで再開する。公開失敗は成功扱いにせず、PR routeの解除条件を報告する。
- **条件付き不要の判定**: 対象行が既にAcceptanceを全て満たす場合のみnot_neededにできる。その場合は同一公開commitの行・tracked link・workflow trigger/jobを証拠として残す。

## 完了と再計画

- readyは具体的なTask/Acceptanceを満たし、必要な文書検証を通してからdoneへ移す。done/blockedへの変更と同じ差分でGOALの旧Workリンクを外す。
- 作業変更の配達は設定済みTAS routeによる通常の非draft PR。PR作成だけで外部CIを成功扱いにせず、通常TAS着地担当がmerge後のCIを扱う。
- runtime証拠は既存TAS task/run/PRに置き、新しい台帳を作らない。長時間実走やCI待ちはこのWorkの完了証拠に混ぜない。
