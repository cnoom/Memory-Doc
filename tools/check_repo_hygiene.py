#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Memory-Doc 仓库卫生检查。

对一次提交区间内新增或修改的文件执行以下检查：

1. 禁止路径：已迁移至 Memory-Art 的美术资源目录不得回流。
2. 文件体积：单文件超过 1 MiB 警告，超过 5 MiB 拒绝；
   确需提交的特殊文本附件可在 tools/repo_hygiene_allowlist.json 中豁免。
3. 仓库体积：pack 超过 50 MiB 时给出提示（只提示，不失败）。

检查基于 Git diff，因此不受 .gitignore 影响，可发现强制加入（git add -f）
的已忽略文件。

用法::

    python tools/check_repo_hygiene.py --base <base-sha> --head <head-sha>
    python tools/check_repo_hygiene.py --all            # 全量巡检，仅提示
    python tools/check_repo_hygiene.py --all --strict   # 全量巡检并失败

退出码：0 = 通过（可能有警告），1 = 发现违规，2 = 参数或 Git 错误。
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

FORBIDDEN_PREFIXES = (
    "Assets/",
    "ImageReview/",
    "美术资源v1/",
    "tools/art/",
)

WARN_BYTES = 1024 * 1024
MAX_BYTES = 5 * 1024 * 1024
REPO_ADVISORY_BYTES = 50 * 1024 * 1024
ALLOWLIST_PATH = "tools/repo_hygiene_allowlist.json"


def _configure_stdout() -> None:
    """在 Windows 控制台强制 UTF-8，避免中文路径输出失败。"""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def _git(repo: Path, *args: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            "git %s 失败：%s"
            % (" ".join(args), proc.stderr.decode("utf-8", "replace").strip())
        )
    return proc.stdout


def human_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KiB", "MiB", "GiB"):
        if value < 1024 or unit == "GiB":
            return "%.2f %s" % (value, unit)
        value /= 1024
    return "%d B" % size


def _parse_diff_entries(raw: bytes) -> list[tuple[str, str]]:
    """解析 git diff --name-status -z 的输出，返回 (状态, 新路径)。"""
    tokens = raw.split(b"\0")
    if tokens and tokens[-1] == b"":
        tokens.pop()
    entries: list[tuple[str, str]] = []
    index = 0
    while index < len(tokens):
        status = tokens[index].decode("ascii", "replace")
        index += 1
        if not status:
            continue
        if status[0] in ("R", "C"):
            if index + 1 >= len(tokens):
                break
            # 重命名/复制：旧路径、新路径；只检查新路径
            index += 1
            path = tokens[index].decode("utf-8", "replace")
            index += 1
        else:
            if index >= len(tokens):
                break
            path = tokens[index].decode("utf-8", "replace")
            index += 1
        entries.append((status, path))
    return entries


def changed_files(repo: Path, base: str, head: str) -> list[tuple[str, str]]:
    raw = _git(
        repo,
        "-c",
        "core.quotepath=false",
        "diff",
        "--name-status",
        "-z",
        "--find-renames",
        "--diff-filter=AMRC",
        base,
        head,
    )
    return _parse_diff_entries(raw)


def all_files(repo: Path, rev: str) -> list[tuple[str, str]]:
    raw = _git(repo, "-c", "core.quotepath=false", "ls-tree", "-r", "-l", rev)
    entries: list[tuple[str, str]] = []
    for line in raw.decode("utf-8", "replace").splitlines():
        if "\t" not in line:
            continue
        meta, path = line.split("\t", 1)
        parts = meta.split()
        if len(parts) >= 4:
            entries.append((parts[3], path))
    return entries


def blob_size(repo: Path, rev: str, path: str) -> int:
    raw = _git(repo, "cat-file", "-s", "%s:%s" % (rev, path))
    return int(raw.strip())


def load_allowlist(repo: Path) -> dict[str, int]:
    """读取体积豁免清单：{路径: 允许的最大字节数}。"""
    path = repo / ALLOWLIST_PATH
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    allowlist: dict[str, int] = {}
    for entry in entries:
        item_path = str(entry.get("path", "")).strip()
        max_bytes = entry.get("max_bytes")
        reason = str(entry.get("reason", "")).strip()
        if not item_path or not isinstance(max_bytes, int) or not reason:
            raise ValueError(
                "豁免条目必须包含 path、max_bytes（整数）与 reason：%r" % (entry,)
            )
        allowlist[item_path] = max_bytes
    return allowlist


def is_forbidden(path: str) -> bool:
    return path.startswith(FORBIDDEN_PREFIXES)


def pack_size_bytes(repo: Path) -> int:
    raw = _git(repo, "count-objects", "-v")
    for line in raw.decode("utf-8", "replace").splitlines():
        if line.startswith("size-pack:"):
            return int(line.split(":", 1)[1].strip()) * 1024
    return 0


def main(argv: list[str] | None = None) -> int:
    _configure_stdout()
    parser = argparse.ArgumentParser(
        description="Memory-Doc 仓库卫生检查（禁止美术资源回流、限制大文件）",
    )
    parser.add_argument("--repo", default=".", help="仓库路径，默认当前目录")
    parser.add_argument("--base", help="基线提交；与 --head 配合检查该区间")
    parser.add_argument("--head", default="HEAD", help="目标提交，默认 HEAD")
    parser.add_argument(
        "--all",
        action="store_true",
        help="全量巡检当前树；默认仅提示，不因存量文件失败",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="全量巡检时也按违规处理（与 --all 配合）",
    )
    args = parser.parse_args(argv)

    repo = Path(args.repo).resolve()
    if args.all:
        if not args.strict:
            # 全量模式为存量巡检：只提示，不阻断
            check_errors_as_warnings = True
        else:
            check_errors_as_warnings = False
        entries = all_files(repo, args.head)
    else:
        if not args.base:
            parser.error("非 --all 模式必须提供 --base")
        check_errors_as_warnings = False
        entries = changed_files(repo, args.base, args.head)

    if not entries:
        print("检查完成：没有新增或修改文件。")
        _report_pack(repo)
        return 0

    allowlist = load_allowlist(repo)
    errors: list[str] = []
    warnings: list[str] = []

    for _status, path in entries:
        if is_forbidden(path):
            message = "禁止路径回流：%s（美术资源正本在 Memory-Art）" % path
            if check_errors_as_warnings:
                warnings.append(message)
            else:
                errors.append(message)
            continue

        size = blob_size(repo, args.head, path)
        limit = allowlist.get(path, MAX_BYTES)
        if size > limit:
            message = "文件超限：%s（%s > %s）" % (
                path,
                human_size(size),
                human_size(limit),
            )
            if check_errors_as_warnings:
                warnings.append(message)
            else:
                errors.append(message)
        elif size > WARN_BYTES:
            warnings.append(
                "文件较大：%s（%s > %s）" % (path, human_size(size), human_size(WARN_BYTES))
            )

    for message in errors:
        print("[FAIL] " + message)
    for message in warnings:
        print("[WARN] " + message)

    print(
        "检查完成：%d 个错误，%d 个警告，共检查 %d 个文件。"
        % (len(errors), len(warnings), len(entries))
    )
    _report_pack(repo)
    return 1 if errors else 0


def _report_pack(repo: Path) -> None:
    size = pack_size_bytes(repo)
    if size > REPO_ADVISORY_BYTES:
        print(
            "[WARN] 仓库 pack 体积 %s 超过 %s，建议启动专项检查。"
            % (human_size(size), human_size(REPO_ADVISORY_BYTES))
        )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, ValueError) as exc:
        print("[ERROR] %s" % exc, file=sys.stderr)
        sys.exit(2)