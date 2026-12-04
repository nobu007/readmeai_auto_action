# GoalDev Log

永続的決定と完了記録を追記する。各エントリに日付と検証を必ず付ける
（原則: contracts `llm-wiki-discipline` の log-is-append-with-correction）。

## 2026-09-26 — llm-wiki スキャフォールド

contracts の llm-wiki-discipline 原則に基づき `docs/llm-wiki/` を新設した。

- **Verification**: 原則 `registry/principles/llm-wiki-discipline.yaml`（contracts リポ commit 3ab5768）。

## 2026-09-26 — 親の確定（jinno確定）

relations.md の親草案を確定版へ訂正した（親: business_operation_notes）。

**Verification**: contracts registry `registry/organization/repositories/readmeai_auto_action.yaml` の spec.parent と一致することを確認（contracts commit ecbc226、validate/lint 0 errors 済み）。

## 2026-12-04 — 実行可能なテストコマンドの確立

`tests/test_action.py` を Docker イメージ・Gemini API・GitHub に依存しない静的契約テスト（action.yml の入力宣言 / Dockerfile の ENTRYPOINT / main.py の構文解析）へ変更し、実コンテナ実行を要する旧 e2e テストは image 未配置時に skip される別クラスへ退避した。リポジトリ標準の `python3 -m unittest discover -s tests` が素の checkout で exit 0 で通る。登録先は ai-hub 側の `hub/targets/readmeai_auto_action/config.yml`（未作成）で、`TAS_TEST_SETUP_REGISTRATION_V1` マーカーで TAS の登録レーンへ委ねた。

**Verification**: 本 checkout で `python3 -m unittest discover -s tests` → `Ran 4 tests ... OK (skipped=1)`、exit 0。同 nodeid を pytest（ai-hub venv）でも 3 passed を確認。`/usr/bin/python3`（3.14）でも同結果。
