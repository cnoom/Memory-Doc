# -*- coding: utf-8 -*-
"""tools/check_repo_hygiene.py 的回归测试。

运行：python -m unittest discover -s tools/tests -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "check_repo_hygiene.py"
MIB = 1024 * 1024
ZERO_SHA = "0" * 40


class HygieneCheckerTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        self._git("init", "-q")
        self._git("config", "user.email", "test@example.com")
        self._git("config", "user.name", "Test")
        (self.repo / "README.md").write_text("# test\n", encoding="utf-8")
        self.base = self._commit("base")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _git(self, *args: str) -> str:
        proc = subprocess.run(
            ["git", "-C", str(self.repo), *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )
        if proc.returncode != 0:
            raise AssertionError("git %s 失败: %s" % (" ".join(args), proc.stderr))
        return proc.stdout

    def _commit(self, message: str) -> str:
        self._git("add", "-A")
        self._git("commit", "-q", "-m", message)
        return self._git("rev-parse", "HEAD").strip()

    def _check(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--repo", str(self.repo), *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
        )

    def _write(self, relative: str, data: bytes) -> None:
        path = self.repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def _blob_sha(self, data: bytes) -> str:
        proc = subprocess.run(
            ["git", "-C", str(self.repo), "hash-object", "--stdin"],
            input=data,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if proc.returncode != 0:
            raise AssertionError(proc.stderr.decode("utf-8", "replace"))
        return proc.stdout.decode("ascii").strip()

    def _write_allowlist(self, entries: list[dict]) -> None:
        payload = json.dumps({"entries": entries}, ensure_ascii=False, indent=2)
        self._write(
            "tools/repo_hygiene_allowlist.json",
            (payload + "\n").encode("utf-8"),
        )

    def _exemption(self, path: str, data: bytes, max_bytes: int | None = None) -> dict:
        return {
            "path": path,
            "blob_sha": self._blob_sha(data),
            "max_bytes": max_bytes if max_bytes is not None else len(data),
            "reason": "test exemption",
        }

    def test_small_text_passes(self) -> None:
        self._write("docs/design/new-note.md", "# 新策划\n".encode("utf-8"))
        head = self._commit("add note")
        result = self._check("--base", self.base, "--head", head)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 个错误", result.stdout)

    def test_forbidden_paths_fail(self) -> None:
        for path in (
            "Assets/UI/icon.png",
            "ImageReview/batches/a.png",
            "美术资源v1/cards/a.png",
            "tools/art/scripts/a.py",
        ):
            with self.subTest(path=path):
                self._write(path, b"x")
                head = self._commit("add forbidden " + path)
                result = self._check("--base", self.base, "--head", head)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("禁止路径回流", result.stdout)
                # 回滚到基线，避免用例之间互相污染
                self._git("reset", "-q", "--hard", self.base)

    def test_large_file_fails(self) -> None:
        self._write("docs/design/large.bin", b"x" * (6 * MIB))
        head = self._commit("add large")
        result = self._check("--base", self.base, "--head", head)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("文件超限", result.stdout)

    def test_medium_file_warns_only(self) -> None:
        self._write("docs/design/medium.bin", b"x" * (int(1.5 * MIB)))
        head = self._commit("add medium")
        result = self._check("--base", self.base, "--head", head)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("文件较大", result.stdout)

    def test_allowlist_exempts_exact_blob(self) -> None:
        data = b"x" * (6 * MIB)
        self._write_allowlist([self._exemption("docs/legit.bin", data)])
        base = self._commit("allowlist")
        self._write("docs/legit.bin", data)
        head = self._commit("add exempt attachment")
        result = self._check("--base", base, "--head", head)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 个错误", result.stdout)

    def test_allowlist_requires_matching_blob_sha(self) -> None:
        old_data = b"old" * (2 * MIB)
        new_data = b"x" * (6 * MIB)
        self._write_allowlist([self._exemption("docs/legit.bin", old_data)])
        base = self._commit("allowlist")
        self._write("docs/legit.bin", new_data)
        head = self._commit("replace with different content")
        result = self._check("--base", base, "--head", head)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("文件超限", result.stdout)

    def test_allowlist_rejects_forbidden_path_entry(self) -> None:
        self._write_allowlist(
            [
                {
                    "path": "Assets/keep.png",
                    "blob_sha": "1" * 40,
                    "max_bytes": 8 * MIB,
                    "reason": "should not apply",
                }
            ]
        )
        self._commit("forbidden allowlist")
        result = self._check("--all", "--strict")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("禁止路径不得加入豁免清单", result.stderr)

    def test_forbidden_path_always_fails_in_all_strict(self) -> None:
        self._write("Assets/keep.png", b"x")
        self._commit("add forbidden")
        result = self._check("--all", "--strict")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("禁止路径回流", result.stdout)

    def test_full_strict_passes_with_stock_allowlist(self) -> None:
        data = b"x" * (6 * MIB)
        self._write("docs/stock.bin", data)
        self._write_allowlist([self._exemption("docs/stock.bin", data)])
        self._commit("stock evidence")
        result = self._check("--all", "--strict")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 个错误", result.stdout)

    def test_full_strict_fails_without_allowlist(self) -> None:
        self._write("docs/stock.bin", b"x" * (6 * MIB))
        self._commit("stock evidence")
        result = self._check("--all", "--strict")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("文件超限", result.stdout)

    def test_missing_base_falls_back_to_full_strict(self) -> None:
        result = self._check(
            "--base",
            "deadbeef" * 5,
            "--head",
            "HEAD",
            "--fallback-all-on-missing-base",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("回退为全量严格检查", result.stdout)

    def test_empty_base_falls_back_to_full_strict(self) -> None:
        result = self._check(
            "--base", "", "--head", "HEAD", "--fallback-all-on-missing-base"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("回退为全量严格检查", result.stdout)

    def test_zero_base_falls_back_to_full_strict(self) -> None:
        result = self._check(
            "--base", ZERO_SHA, "--head", "HEAD", "--fallback-all-on-missing-base"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("回退为全量严格检查", result.stdout)

    def test_missing_base_without_fallback_errors(self) -> None:
        result = self._check("--base", "deadbeef" * 5, "--head", "HEAD")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("为空、全零或不可达", result.stderr)

    def test_multi_commit_push_detects_earlier_forbidden_file(self) -> None:
        self._write("Assets/early.png", b"x")
        self._commit("commit 1 adds forbidden")
        self._write("docs/design/note.md", b"# note\n")
        head = self._commit("commit 2 adds note")
        result = self._check("--base", self.base, "--head", head)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("Assets/early.png", result.stdout)

    def test_multi_commit_push_detects_earlier_large_file(self) -> None:
        self._write("docs/design/early.bin", b"x" * (6 * MIB))
        self._commit("commit 1 adds large")
        self._write("docs/design/note.md", b"# note\n")
        head = self._commit("commit 2 adds note")
        result = self._check("--base", self.base, "--head", head)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("文件超限", result.stdout)

    def test_deleting_forbidden_path_passes(self) -> None:
        self._write("Assets/old.png", b"x")
        with_art = self._commit("add old art")
        (self.repo / "Assets" / "old.png").unlink()
        deleted = self._commit("delete old art")
        result = self._check("--base", with_art, "--head", deleted)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_force_added_ignored_large_file_fails(self) -> None:
        (self.repo / ".gitignore").write_text("*.bin\n", encoding="utf-8")
        base = self._commit("ignore bin")
        self._write("docs/forced.bin", b"x" * (6 * MIB))
        self._git("add", "-f", "docs/forced.bin")
        self._git("commit", "-q", "-m", "force add")
        head = self._git("rev-parse", "HEAD").strip()
        result = self._check("--base", base, "--head", head)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("文件超限", result.stdout)


if __name__ == "__main__":
    unittest.main()