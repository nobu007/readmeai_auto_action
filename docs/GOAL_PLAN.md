# readmeai_auto_action — 長期計画

<!-- BEGIN: GENERATED -->

計画確認日: 2026-12-12。基準: `3966114540bb0f6bda370e9ea3211725a9ef2632`。
文書の役割: 本書は長期成果とPlan IDの正本。`MILESTONES.md` はWork ID・Task・Acceptance、`GOAL.md` はready Workへの単一ポインタ、`DOT.md` はその実行条件を持つ。`PURPOSE.md` と `LOOP.md` は既存の目的・実行規約として維持する。

## 目的と変更してはいけない条件

- 目的: GitHub Action利用者が、対象リポジトリのREADMEから翻訳版を生成する処理を既存のAction入力で実行できるようにする（根拠: `README.md`, `action.yml`）。
- 最終的な成果と判定範囲: Actionの公開入力、実行経路、READMEの記述が一致し、利用者が正しい使い方と制約を判断できる。実際のGemini API処理やGitHub上のlive実行は、個別の権限・証拠がある作業だけで扱う。
- 保護制約・資源・権限: `LOOP.md` の1 run 1改善、秘密情報・本番APIの禁止、push/deploy禁止を維持する。TASのenabled/paused、global pause、host/budget gateを変更・迂回しない。計画整備だけではDot起動や実装を行わない。
- 他担当/外部システムとの責務境界: 本repoはAction metadata、Docker entrypoint、`main.py` とrepo内文書を所有する。`readmeai_auto`、Gemini API、GitHub Actions/CLIの外部挙動は各正本に従い、他repoは編集しない。

## 事業ゴールと計画IDの対応

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|RAA-PLAN-README-TRANSLATION|none（Task Packetに事業参照なし）|none|none|none|README翻訳Actionのrepo内公開契約・文書|Action利用者が実際の入力と動作を正しく把握できる状態|

この計画は事業計画ではなく、repoの `PURPOSE.md` / `README.md` に基づく。Plan IDはこの目的に対して安定して再利用する。計画キーは `readmeai_auto_action + no business reference + RAA-PLAN-README-TRANSLATION`。計画scope内の実装・公開契約の変更、目的/制約の所有者変更、Workの受入/失敗、Plan/Work/GOAL/DOT参照の欠落・重複時だけ再評価する。

## 全体構造と現在地

|実際の経路/責務|コード・契約|実装/受入/運転の状態|証拠と観測日|残る原因|
|---|---|---|---|---|
|Action入力|`action.yml`|入力名とDocker実行方式を静的確認|`action.yml`、2026-12-12|利用側workflowでの実受入は未確認|
|コンテナ起動|`Dockerfile`|Python 3.12、`main.py` entrypointを静的確認|`Dockerfile`、2026-12-12|外部依存を含むlive実行は未確認|
|README処理・PR作成|`main.py`|処理分岐とGitHub CLI呼出しを静的確認|`main.py`、2026-12-12|外部API/認証を使う実受入は未確認|
|repo内テスト|`.github/workflows/test.yml`, `tests/`|workflowとテストファイルの存在を確認|各path、2026-12-12|この計画作成runでは製品suite未実行|
|READMEのworkflow索引|`README.md`|不在の`.github/workflows/dd`をdeployment workflowとして記載|`README.md` と `.github/workflows/test.yml`、2026-12-12|ready Work `RAA-W-README-WORKFLOW-LINK` で修正|

## 以前の計画から変える判断

|以前の前提・順序|最新の事実|維持/変更/後回し/終了|理由・影響先|
|---|---|---|---|
|READMEのProject Indexがworkflowを説明している|索引は存在しない`dd`を指すが、実在workflowは`test.yml`でpush/PR時のテストを行う|変更|実在するsourceと公開説明の不一致を、既存LOOPの文書不一致候補として1件だけ修正する|

## 到達状態から逆算した段階

|段階|利用者が得る成果|必要な証拠|未達原因・依存|次の実行波に進む条件|
|---|---|---|---|---|
|1. repo内の案内を正す|READMEのworkflow案内が実在ファイルとその用途を示す|リンク先がGit管理されたworkflowで、記述がworkflow内容と一致|現在のProject Indexに誤ったpathと用途がある|`RAA-W-README-WORKFLOW-LINK`のAcceptanceを満たす|
|2. Action契約を限定受入する|利用者が入力・実行・出力・権限境界を理解できる|`action.yml`からentrypoint/処理結果までの対応と、権限を使わない検証証拠|live実行や必要なGitHub権限の実効性は未確認|1段階の受入後、実コードと既存testsから具体的な契約差分が確認できた場合だけWorkを選ぶ|

現在の実行波は [MILESTONES.md](MILESTONES.md) に定義する。長期状態の到達やlive運転の成功を、この静的確認だけで主張しない。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
