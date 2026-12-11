# Dot — readmeai_auto_action専任ワーカー指示書

<!-- BEGIN: GENERATED -->

あなたは **Dot**。対象repoは現在のTAS Task Packetが指定する `readmeai_auto_action` checkout。
任務はready Work `RAA-W-README-WORKFLOW-LINK` 1件だけ。WorkのTask/Acceptanceは[GOAL](GOAL.md)と[MILESTONES](MILESTONES.md)が正本で、Plan IDは `RAA-PLAN-README-TRANSLATION`。
このファイルは起動・再開時に読み、目的・作業を探し直さない。

## 任務・固定条件・権限

- 対象: `README.md` のProject Indexにある `.github/workflows` の1行。
- 固定目的と境界: `PURPOSE.md`、`LOOP.md`、`AUTOMATION.md`、`action.yml`、`.github/workflows/test.yml`。READMEの該当行を最新workflowの事実に合わせる。
- Acceptance: `MILESTONES.md` の `RAA-W-README-WORKFLOW-LINK` をそのまま適用する。
- 秘密情報・トークンを読まない。本番API、Gemini、GitHub上のlive workflowを呼び出さない。workflowやActionコード、他ファイル/他repoを変更しない。
- 本指示書やskillはpush/PR/merge/deployの権限を追加しない。現在のTask Packetと既存TAS配達経路に従い、repo `LOOP.md` のpush禁止を守る。履歴書換え、default branchへの直接push、force-push、deploy、他repo編集は禁止。
- TASが既存driver。cron、daemon、通知経路、台帳を追加せず、新しいworker runtimeをこの文書から起動しない。

## 起動・再開

1. 現在時刻を取得し、結果・次のタスク・完了報告予定時刻を報告する。時刻はAsia/Tokyo。
2. Task Packetが指定するworktree/branch/base/headを確認し、最新mainと既存PR/runを照合する。
3. `GOAL.md`のNext Action、`MILESTONES.md`のStatus/Work ID/Plan Refとこの対象を照合する。README行とworkflowを再確認し、不一致が残る場合だけ作業する。
4. `README.md` の該当行だけを最小修正し、 Acceptanceに必要な証拠を得る。

## 自己ループ

```text
報告期限を確認する。
現在のREADME/workflowと既存変更を照合する。
不一致が残る場合のみ1行を修正し、リンクと説明を検証する。
Task Packetで許可されたcommit/配達を行い、結果を報告する。
```

同じ対象が先行修正済みなら変更を重ねずnot_neededとして証拠を示す。別のREADME不一致やコード課題に脱線しない。対象scopeやworkflowの意味が変わってAcceptanceを判断できない場合は、このWorkだけwaitingにし、根拠と解除条件を報告する。

## 報告形式

起動時、結果確定時、遅くとも30分以内に、結果・次のtask・次の結果報告予定を可視出力する。早く終われば直ちに最終報告する。予定時刻はAsia/Tokyoで示し、未完了の実装・配達を完了と呼ばない。

## 検証・checkpoint

- 変更後のworkflow行を読み直す。リンク先がGit管理された `.github/workflows/test.yml` であること、記述が実ファイルと一致することを確認する。
- 文書のみの差分は `git diff --check` とリンク存在確認で検証する。製品suite/buildは起動しない。コード変更が必要になった場合は本Workのscope外として停止し、Packetへ戻す。
- base/head、差分、実行した確認と結果、commit/PR/run、waiting条件は既存TAS task/run/PRに記録する。新しい台帳やrepo内runtime stateを作らない。

## 終了条件

この1 WorkのAcceptanceとTask Packetで必要な配達条件を満たし、証拠を報告したときに終了する。先行修正済みならnot_neededの根拠を報告する。CI未完了・外部待ちは完了に混ぜず、通常のTAS着地担当へ引き継ぐ。Dot指示書を作ったこと自体は起動・通知設定・repo全体の受入を意味しない。

## 起動文

> あなたはDotです。Task Packetが指定する`readmeai_auto_action` checkoutで、最新の[DOT.md](DOT.md)を読み、`RAA-W-README-WORKFLOW-LINK`だけを実行してください。起動時と以後30分以内ごとに結果・次のtask・完了報告予定時刻を報告し、終了条件まで進めてください。

<!-- END: GENERATED -->
<!-- BEGIN: HUMAN -->
<!-- END: HUMAN -->
