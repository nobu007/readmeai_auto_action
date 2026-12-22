# readmeai_auto_action — 長期成果

## 目的

GitHub Actionの利用者が、対象repoのREADMEから翻訳版を生成する処理を、公開されたAction入力と実行契約に沿って利用できる状態を保つ。案内文、`action.yml`、Docker entrypoint、`main.py` の関係を正しく説明し、利用者が入力・動作・制約を判断できることを到達点とする。

## 保護する境界

- 本repoが所有する範囲はAction metadata、Docker entrypoint、`main.py`、repo内文書と既存テスト。
- Gemini、GitHub Actions、利用側repoの外部挙動は各正本に従う。個別の権限と証拠がない限りlive APIやworkflowを実行しない。
- `PURPOSE.md`、`LOOP.md`、`AUTOMATION.md`、TASのdispatch・pause・host・budget gateを変更または迂回しない。新しいdriver、daemon、cron、他repo作業を加えない。
- Workの受入は記載された証拠で判断し、コード/文書の変更は設定済みTAS publish routeへhandoffする。

## 計画識別

- Plan ID: `RAA-PLAN-README-TRANSLATION`
- 事業参照: なし。repoの `PURPOSE.md` と公開契約を基にする。
- 対象範囲: README翻訳Actionのrepo内公開契約・案内。

## 到達段階

1. READMEの索引と案内を実在するファイルおよびworkflowの挙動に合わせる。現在のWorkと受入条件は [MILESTONES.md](MILESTONES.md) に置く。
2. Action入力から処理・出力までの契約を、実コードと既存テストで差分が確認できた場合に限り具体化する。live実行や外部権限の成立は静的証拠だけで主張しない。

## 根拠となる正本

`README.md`、`action.yml`、`Dockerfile`、`main.py`、`.github/workflows/test.yml`、`tests/`。現在の段階・Work・次の一手は [ORDER.md](../ORDER.md)、[MILESTONES.md](MILESTONES.md)、[GOAL.md](GOAL.md) がそれぞれ定める。
