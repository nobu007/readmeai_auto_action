"""オフラインで実行できる Action 契約テスト。

素の checkout（Docker イメージ・Gemini API・GitHub 認証なし）で
`python3 -m unittest discover -s tests` が exit 0 で通ることを保証する。
実コンテナ実行を要する end-to-end 検証は image 内でのみ有効なため
別のクラスへ退避し、image 未配置環境では skip される。
"""

import ast
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
# main.py が前提とする（Docker イメージ内でのみ存在する）翻訳ツール本体。
IMAGE_TOOL_DIR = pathlib.Path("/usr/src/app/readmeai_auto")


class TestAction(unittest.TestCase):
    """Action 定義の静的契約。外部リソースに一切依存しない。"""

    def test_action_yml_declares_inputs(self):
        action_yml = (ROOT / "action.yml").read_text(encoding="utf-8")
        for name in ("repo", "language", "exclude", "folder"):
            self.assertIn(f"{name}:", action_yml)

    def test_dockerfile_entrypoint_points_to_main(self):
        dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
        entrypoints = [
            line for line in dockerfile.splitlines() if line.startswith("ENTRYPOINT")
        ]
        self.assertEqual(len(entrypoints), 1)
        self.assertIn("main.py", entrypoints[0])

    def test_main_module_parses(self):
        ast.parse((ROOT / "main.py").read_text(encoding="utf-8"))


class TestActionIntegration(unittest.TestCase):
    """実コンテナ実行を要する end-to-end 実行（image 未配置なら skip）。"""

    @unittest.skipUnless(
        IMAGE_TOOL_DIR.is_dir(), f"{IMAGE_TOOL_DIR} is missing (action image only)"
    )
    def test_action_runs(self):
        result = subprocess.run(
            [sys.executable, "main.py"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
