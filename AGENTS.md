# AGENTS.md — readmeai_auto_action

このリポジトリはTAS共通のリポジトリ運用標準（`tas-repository-standard` の `registry/standards.yaml`）に接続し、この入口の保守には `repository-standard-maintenance` スキルを用いる。共有ルールの本文は正本側に置き、ここへ複製しない。

- 共通運用の仕組みへの接続: `tas-repository-standard` / `registry/standards.yaml` / `repository-standard-maintenance`
- ローカル正本: [PURPOSE.md](PURPOSE.md)（目的）、[LOOP.md](LOOP.md)（自律ループ）、[AUTOMATION.md](AUTOMATION.md)（発火・停止）、[docs/GOAL.md](docs/GOAL.md)（現行ゴール）、[docs/MILESTONES.md](docs/MILESTONES.md)（Work一覧）、[docs/DOT.md](docs/DOT.md)（専任ワーカー指示）
- 接続検証: 共有sourceの `python3 <staged-skill-source>/tools/check_agents_wiring.py <repo>` または標準checkoutの `python3 tools/check_agents_wiring.py <repo>`（exit 0 = wired）
