# Repository relations
Repository: readmeai_auto_action

## 階層関係（エスカレーション経路）

- 親: business_operation_notes（jinno確定 2026-09-26）
- 根拠: 開発ワークフロー共通のツール（GitHub Action）
- 出典: contracts registry `registry/organization/repositories/readmeai_auto_action.yaml` の spec.parent（contracts commit ecbc226）。2026-09-26 の一括レビュー表output/repo-parent-review-2026-09-26.md（ローカル output ディレクトリ）を jinno が現状案で承認。

## テストコマンドの登録先（ai-hub）

- 関係: 本リポのテストコマンドは「本リポ」ではなく ai-hub リポの `hub/targets/readmeai_auto_action/config.yml` に登録する。TAS の capability 同期は当該 config の `evaluation.test_command` のみを `capability_manifest.test_command` として投射し、`quality_gates` / `execution` も同じ config 内に置く。
- 出典: tas_autopilot `tas_autopilot/control_plane/target_sync.py`（sha256 0bae8d85b1cf8d1904de4526e1cf3cb6a12db0c218c0e9efd160ce3ab0d57761）、`tas_autopilot/control_plane/bug_fix_admission.py`（sha256 8827f7a027ac7da2e8402e4b8d1a75e8c86dc49b4233a5787eeb344453a7bb6e）。2026-12-04 確認。
- 未実施（今回の run が持ち越す）: `hub/targets/readmeai_auto_action/config.yml` は未作成。対象 checkout 外の面のため、本 run は検証済みコマンドを `TAS_TEST_SETUP_REGISTRATION_V1` マーカーで TAS の登録レーンへ委ねた（登録 PR は ai-hub 側で起票）。
