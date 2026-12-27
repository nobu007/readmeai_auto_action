# readmeai_auto_action — 長期成果

## 目的と変更してはいけない条件

- **目的**: GitHub Actionの利用者が、公開された入力と実際の処理をREADMEから理解し、Action metadata・Docker entrypoint・実装の契約に沿って利用できる状態を保つ。
- **最終成果**: READMEの利用案内が、`action.yml`、`Dockerfile`、`main.py` およびrepo内workflowの実在する振る舞いと一致し、利用者が入力・動作・制約を判断できる。
- **事業参照**: Task Packetに許可済みの事業IDはない。既存の `PURPOSE.md` に基づくrepo目的を使い、事業ゴールやIDを作らない。
- **保護条件**: 本repoが所有するmetadata、entrypoint、実装、文書、既存testsの範囲で進める。Gemini API、GitHub Actions実行環境、利用側repoは各所有者の責務。live API/workflowを呼ばず、認証情報を読まず、権限・TAS driver・dispatch/pause/host/budget gateを変えない。既存TAS routeを使う。

## 計画キー

|Plan ID|Business ID|Goal ID@Revision|Business Activity ID|許可済みTask/Receipt Ref|対象範囲|計画ノード|
|---|---|---|---|---|---|---|
|`RAA-PLAN-README-TRANSLATION`|none（Task Packetに事業参照なし）|none|none|none|README翻訳Actionのrepo内契約・案内|READMEと公開入力、実行経路の説明を正本および実装証拠に一致させる|

Plan IDは既存目的の継続IDであり、文言・commit・再試行では変更しない。GOALからWorkへ進み、Workの `Plan Ref` とDOTの対象Work IDをこの計画へ接続する。受入済みWorkの証拠、入力ID/承認の変化、目的・保護条件の変更、計画範囲内で前提を崩す新証拠、または参照欠落・重複が再評価条件。これらがないときは計画全体を作り直さない。

## 全体構造と現在地

|経路/責務|正本・実装|状態|この計画での扱い|
|---|---|---|---|
|利用者向け案内|`README.md`|一部不一致。Project Indexのworkflow行がtracked workflowと結び付かず、誤ったdeployment説明を含む。|現在のWorkで直す。|
|Action契約と処理|`action.yml`、`Dockerfile`、`main.py`|repo内の実装正本。今回のworkflow案内Workでは変更対象外。|新しい案内差分が実装証拠で必要になった場合だけ再評価する。|
|repo内検証workflow|`.github/workflows/test.yml`|tracked。`push` to `main` と `pull_request` で `test` job を実行する。|READMEのリンク・説明の照合元。workflow自体は変更しない。|
|既存テスト|`tests/`|repo内検証資産。今回の文書Workでは起動しない。|コード契約のWorkが必要になった場合、該当する既存testsを使う。|
|driver・配達|`AUTOMATION.md`、`LOOP.md`、TAS登録route|TASが自律開発を駆動する。|新規driverや定期処理を作らず、変更があるときは設定済みrouteへhandoffする。|

## 以前の計画から変える判断

|判断|最新の直接証拠|決定|影響|
|---|---|---|---|
|README workflow案内は実態を説明している|`README.md` Project Indexに `/home/jinno/git/readmeai_auto_action/blob/master/.github/workflows/dd` への絶対リンクがあり、deployment/releaseを説明。一方、`.github/workflows/test.yml` はtrackedで、`push` to `main` と `pull_request` に対し `test` jobを実行する。|維持する計画ノード内で、この不一致だけを最初のready Workとして修正する。|READMEのworkflow行とその直接検証だけを対象にする。Actionコード、workflow、外部サービスには広げない。|
|次のWorkを先取りできる|Action契約に関する新しい実装証拠は今回確認していない。|後続候補を発行しない。現在のWork受入後、新証拠がある場合に該当範囲だけ再評価する。|未確認の課題を作業や結論として記録しない。|

## 到達段階

|段階|利用者が得る成果|必要な証拠|依存・未達原因|次段階へ進む条件|
|---|---|---|---|---|
|1. README案内の正確性|READMEから実在するworkflowへ移動でき、用途を正しく理解できる。|対象行の相対repo内リンク、tracked file、workflow triggerとjobとの内容一致。|現在は壊れた絶対リンクと誤ったdeployment主張がある。|[現在のWork](MILESTONES.md#work-raa-w-readme-workflow-link) のAcceptanceを満たす。|
|2. Action契約の説明|公開入力からREADME変換処理までの案内が実装・既存テストに沿う。|`action.yml`、entrypoint、`main.py` と該当testsを直接照合した証拠。|具体的な不一致を示す新証拠がまだない。|第1段階後に計画範囲の新証拠が見つかった場合のみ、1つの具体的なWorkとして計画する。|
|3. 運転・外部境界|利用者が実行条件と外部依存を誤認せず、repoの権限境界が維持される。|所管の実行・受入証拠。静的資料だけでlive成功を主張しない。|外部workflow/APIは他の所有者・環境に依存する。|許可済みの実行証拠が存在し、既存TAS gateで受入可能なときだけ進める。|

長期成果は現在の一件が終わっても維持する。現在の作業枠、依存、Acceptanceは [ORDER.md](../ORDER.md) と [Work一覧](MILESTONES.md) を正本とし、ここへ実行日誌を重ねない。
