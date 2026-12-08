#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Memory-Doc 仓库卫生检查。

对一次提交区间内新增或修改的文件执行以下检查：

1. 禁止路径：已迁移至 Memory-Art 的美术资源目录不得回流。
2. 文件体积：单文件超过 1 MiB 警告，超过 5 MiB 拒绝；
   确需保留的历史文件可在 tools/repo_hygiene_allowlist.json 中
   按「路径 + Git Blob SHA + 最大字节数」精确豁免。
3. 仓库体积：pack 超过 50 MiB 时给出提示（只提示，不失败）。

检查基于 Git diff，因此不受 .gitignore 影响，可发现强制加入（git add -f）
的已忽略文件。

基线不可达、为空或全零时（典型场景：force-push 后的 push 事件），
使用 ``--fallback-all-on-missing-base`` 回退为全量严格检查，
避免只检查 ``HEAD^`` 而漏掉较早提交引入的违规文件。

用法::

    python tools/check_repo_hygiene.py --base <base-sha> --head <head-sha>
    python tools/check_repo_hygiene.py --base <base-sha> --head <head-sha> \
        --fallback-all-on-missing-base
    python tools/check_repo_hygiene.py --all            # 全量巡检，仅提示
    python tools/check_repo_hygiene.py --all --strict   # 全量巡检并失败

退出码：0 = 通过（可能有警告），1 = 发现违规，2 = 参数或 Git 错误。
"""

from __future__ import annotations

import argparse
import json
import re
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
_BLOB_SHA_RE = re.compile(r"^[0-9a-f]{40}$")
_ZERO_SHA = "0" * 40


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


def all_files(repo: Path, rev: str) -> list[tuple[str, int, str]]:
    """返回 (blob_sha, size, path) 列表。"""
    raw = _git(repo, "-c", "core.quotepath=false", "ls-tree", "-r", "-l", rev)
    entries: list[tuple[str, int, str]] = []
    for line in raw.decode("utf-8", "replace").splitlines():
        if "\t" not in line:
            continue
        meta, path = line.split("\t", 1)
        parts = meta.split()
        if len(parts) >= 4:
            entries.append((parts[2], int(parts[3]), path))
    return entries


def blob_size(repo: Path, rev: str, path: str) -> int:
    raw = _git(repo, "cat-file", "-s", "%s:%s" % (rev, path))
    return int(raw.strip())


def blob_sha(repo: Path, rev: str, path: str) -> str:
    raw = _git(repo, "rev-parse", "%s:%s" % (rev, path))
    return raw.decode("ascii", "replace").strip()


def commit_exists(repo: Path, rev: str) -> bool:
    proc = subprocess.run(
        ["git", "-C", str(repo), "cat-file", "-e", "%s^{commit}" % rev],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return proc.returncode == 0


def load_allowlist(repo: Path) -> dict[str, dict[str, object]]:
    """读取体积豁免清单：{路径: {blob_sha, max_bytes, reason}}。"""
    path = repo / ALLOWLIST_PATH
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    allowlist: dict[str, dict[str, object]] = {}
    for entry in entries:
        item_path = str(entry.get("path", "")).strip()
        blob_sha_value = str(entry.get("blob_sha", "")).strip().lower()
        max_bytes = entry.get("max_bytes")
        reason = str(entry.get("reason", "")).strip()
        if (
            not item_path
            or not _BLOB_SHA_RE.match(blob_sha_value)
            or not isinstance(max_bytes, int)
            or not reason
        ):
            raise ValueError(
                "豁免条目必须包含 path、blob_sha（40 位十六进制）、"
                "max_bytes（整数）与 reason：%r" % (entry,)
            )
        if is_forbidden(item_path):
            raise ValueError("禁止路径不得加入豁免清单：%s" % item_path)
        allowlist[item_path] = {
            "blob_sha": blob_sha_value,
            "max_bytes": max_bytes,
            "reason": reason,
        }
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
    parser.add_argument(
        "--fallback-all-on-missing-base",
        action="store_true",
        help="基线为空、全零或不可达时，回退为全量严格检查",
    )
    args = parser.parse_args(argv)

    repo = Path(args.repo).resolve()
    full_scan = args.all
    strict = args.strict
    base = (args.base or "").strip()

    if not full_scan:
        base_missing = not base or base == _ZERO_SHA or not commit_exists(repo, base)
        if base_missing:
            if not args.fallback_all_on_missing_base:
                raise RuntimeError(
                    "基线 %r 为空、全零或不可达；"
                    "使用 --all --strict 或 --fallback-all-on-missing-base" % base
                )
            print(
                "[WARN] 基线 %r 不可达或为空，回退为全量严格检查。"
                % (base or "<empty>")
            )
            full_scan = True
            strict = True

    if full_scan:
        entries = all_files(repo, args.head)
        print("检查模式：全量%s巡检。" % ("严格" if strict else "提示"))
    else:
        entries = changed_files(repo, base, args.head)
        print("检查模式：差异检查（%s..%s）。" % (base[:12], args.head[:12]))

    if not entries:
        print("检查完成：没有新增或修改文件。")
        _report_pack(repo)
        return 0

    check_errors_as_warnings = full_scan and not strict
    allowlist = load_allowlist(repo)
    errors: list[str] = []
    warnings: list[str] = []

    for entry in entries:
        if full_scan:
            sha, size, path = entry
        else:
            path = entry[1]
            size = blob_size(repo, args.head, path)
            sha = blob_sha(repo, args.head, path)

        if is_forbidden(path):
            # 禁止路径在任何模式下都必须作为错误，不得静默放行
            errors.append(
                "禁止路径回流：%s（美术资源正本在 Memory-Art）" % path
            )
            continue

        exempt = allowlist.get(path)
        if (
            exempt is not None
            and exempt["blob_sha"] == sha
            and size <= exempt["max_bytes"]
        ):
            continue

        if size > MAX_BYTES:
            message = "文件超限：%s（%s > %s）" % (
                path,
                human_size(size),
                human_size(MAX_BYTES),
            )
            if check_errors_as_warnings:
                warnings.append(message)
            else:
                errors.append(message)
        elif size > WARN_BYTES:
            warnings.append(
                "文件较大：%s（%s > %s）"
                % (path, human_size(size), human_size(WARN_BYTES))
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