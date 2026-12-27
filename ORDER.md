# 短期作業順序 — readmeai_auto_action

長期成果は [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)。現在のWorkと受入条件は [docs/MILESTONES.md](docs/MILESTONES.md)、唯一の実行入口は [docs/GOAL.md](docs/GOAL.md)。

## 計画ノード

- **Plan ID**: `RAA-PLAN-README-TRANSLATION`（既存IDを継続）
- **到達点**: GitHub Action利用者がREADMEと公開入力・実行経路から実際の振る舞いを正しく理解できる。
- **事業参照**: Task Packetに許可済みIDなし。repoの `PURPOSE.md` に基づく。
- **現在の成果**: Project Indexのworkflow行をtracked `.github/workflows/test.yml` に結び、そのtriggerとtest jobを説明する。
- **順序**: [RAA-W-README-WORKFLOW-LINK](docs/MILESTONES.md#work-raa-w-readme-workflow-link) のみ。受入後、新しい実装証拠がある場合に限り依存する次Workを立てる。

## 運用上の境界

現在のTask Packet、[LOOP.md](LOOP.md)、既存TAS driver/gateに従う。計画文書は実装・Dot起動・dispatchを行わず、repo enabled/paused、global pause、host/budget gateを変更しない。変更は設定済みTAS publish routeで非draft PRへhandoffし、mergeはTASに任せる。今回の計画Workの作業枠は約30分（Asia/Tokyo）。
