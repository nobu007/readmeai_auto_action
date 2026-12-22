# 短期作業順序 — readmeai_auto_action

長期成果の正本は [docs/GOAL_LONG_TERM.md](docs/GOAL_LONG_TERM.md)。現在のゴールと唯一の次作業は [docs/GOAL.md](docs/GOAL.md) から [docs/MILESTONES.md](docs/MILESTONES.md) を参照する。

## 現在の順序

1. `RAA-W-README-WORKFLOW-LINK`: READMEのworkflow案内をtracked `.github/workflows/test.yml` と一致させる。Task/Acceptanceと証拠は [Workカード](docs/MILESTONES.md#work-raa-w-readme-workflow-link) に記載。
2. このWorkの受入後、Action契約に関する新しい実装証拠が見つかった場合だけ、次の具体的Workを計画する。候補や結論を先取りしない。

## 運用上の境界

既存TAS driverとgateを使う。計画文書はdispatchを起動せず、enabled/pausedを変更しない。実装・文書変更は設定済みのTAS publish routeで通常の非draft PRへhandoffする。
