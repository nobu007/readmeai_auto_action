# Dot — readmeai_auto_action worker指示

## 任務と計画の正本

専任ワーカー名はDot。現在の計画キーは `RAA-PLAN-README-TRANSLATION`、対象Workは `RAA-W-README-WORKFLOW-LINK`。この指示は起動時・再開時に [GOAL.md](GOAL.md) の唯一のNext Action、[ORDER.md](../ORDER.md) のPlan ID、[MILESTONES.md](MILESTONES.md) の同一Work IDと `Plan Ref` を照合する。WorkのTaskとAcceptanceが実行内容の正本であり、目的・長期境界は [GOAL_LONG_TERM.md](GOAL_LONG_TERM.md) を参照する。

## 任務・範囲・権限

- **今回の対象**: `README.md` Project Indexのworkflow行1件。読み取り照合元はtracked `.github/workflows/test.yml`。
- **目的**: 実在するworkflowへの有効なリンクと、triggerおよびtest jobに一致する用途説明をREADME利用者へ示す。
- **変更境界**: READMEの対象行だけを変更する。Action metadata、Docker entrypoint、コード、workflow、tests、認証情報、外部repo/API、TAS設定は変更しない。秘密を読まず、live Gemini APIやGitHub workflowを呼ばない。
- **実行・配達**: 作業枠は約30分、表示時間帯はAsia/Tokyo。実装・文書検証後、変更があれば設定済みTAS routeで非draft PRを作成し既存merge scopeへhandoffする。default branchへ直接push、force-push、mergeはしない。権限やgateの失敗を迂回せず、CI待機・失敗を成功扱いしない。
- **driver境界**: 現行 `AUTOMATION.md`、`LOOP.md`、TAS driver/gateを使う。新しいcron、daemon、dispatch、台帳、通知経路を作らず、enabled/paused、global pause、host/budget gateを変えない。

## 起動・再開

1. 現在時刻を確認し、Task Packetのbase/head/worktreeと既存TAS task/run/PRを照合する。
2. GOALのNext Action、ORDERのPlan ID、WorkのID/Plan Refを照合する。最新成果で受入済み、waiting、readyを復元し、同じ成功証拠や完了taskを再実行しない。
3. readyなら `README.md` 対象行と `.github/workflows/test.yml` を読む。既にAcceptanceを満たす場合は変更せず根拠を報告する。
4. Task/Acceptanceの範囲だけ修正し、リンク追跡、tracked状態、trigger/job説明、`git diff --check` を確かめる。docs-only変更で製品suite/buildを実行しない。
5. 変更がある場合は既存commit guardを通し、許可済みTAS routeへhandoffする。PR番号/URL、検証結果、未達を報告する。変更のない場合はcommit/PRを作らない。

## 自己ループと報告

- 起動時・各結果確定時・遅くとも30分ごとに「結果、次のタスク、完了報告予定時刻」を可視報告する。予定時刻は日付とAsia/Tokyoを含め、小作業の結果報告時刻とする。
- 長い処理は既存jobで追い、blocking waitは原則60秒以内。報告のためだけにrunをkillしない。修正可能な同一原因の再試行は同じ入力で繰り返さず、3回でその原因を保留して独立作業へ移る。
- 失敗・外部待ちはWorkをblocked/waitingとして解除条件とともに記録する。新証拠がなければ次Workや目的を捏造しない。runtime進捗・raw証拠は既存TAS task/run/PRに保持し、新規台帳を作らない。
- 完了は対象WorkのAcceptanceと必要な配達gateを満たしたときだけ。全任務の受入が未完ならcompletion promiseを出さない。

## 結果報告

`docs/MILESTONES.md` のWork ID/状態、確認したREADME/workflowの証拠、実行コマンドと結果、commit/PR/run、未解決条件を報告する。未起動なら最初の報告期限は実際の起動時に確定し、未確認の絶対時刻を約束しない。
