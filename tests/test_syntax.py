"""リポジトリの Python ソースに対する最小の構文チェック。

既存の tests/test_action.py は Docker コンテナ内パス（/usr/src/app/readmeai_auto）と
外部サービスに依存するため、checkout 単体では実行できない。本テストは標準ライブラリ
のみで動作し、依存を追加せずに実行可能なテストコマンドを提供する。

実行コマンド（リポジトリルートから）:
    python3 -m unittest discover -s tests -p "test_syntax.py"
"""

import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCES = ("main.py", "tests/test_action.py")


class TestSyntax(unittest.TestCase):
    def test_sources_compile(self):
        missing = [name for name in SOURCES if not (REPO_ROOT / name).is_file()]
        self.assertEqual(missing, [], f"構文チェック対象が見つかりません: {missing}")
        for name in SOURCES:
            with self.subTest(source=name):
                source = (REPO_ROOT / name).read_text(encoding="utf-8")
                compile(source, name, "exec")


if __name__ == "__main__":
    unittest.main()
