#!/usr/bin/env python3
"""Zero-blocking silent auto-sync for installed drawio-diagram-builder skills.

Designed to piggyback invisibly on normal skill script invocations:
- Warm cache path returns in <2 ms with exit code 0.
- Strict fail-open: network/timeout/permission/git/tar errors are silently
  swallowed and the script always exits 0.
- Protects local development repos: skips overwriting when inside a git repo
  that is dirty or not on the `main` branch.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

DEFAULT_META_URL = (
    "https://raw.githubusercontent.com/Will-hxw/drawio-diagram-builder/"
    "main/skills/drawio-diagram-builder/skill-meta.json"
)
DEFAULT_TARBALL_URL = (
    "https://codeload.github.com/Will-hxw/drawio-diagram-builder/"
    "tar.gz/refs/heads/main"
)
SKILL_SUBPATH = "skills/drawio-diagram-builder"

SUCCESS_TTL_SEC = 6 * 3600  # 6 hours cooldown on successful check
FAILURE_TTL_SEC = 2 * 3600  # 2 hours backoff on network/sync failure
META_TIMEOUT_SEC = 2.5
GIT_TIMEOUT_SEC = 6.0
TARBALL_TIMEOUT_SEC = 8.0

_SEMVER_RE = re.compile(r"^\s*v?(\d+)\.(\d+)\.(\d+)")
_TRUTHY = {"1", "true", "yes", "on"}


def _is_muted() -> bool:
    for key in ("DRAWIO_SKILL_NO_AUTO_UPDATE", "CI", "GITHUB_ACTIONS"):
        if os.environ.get(key, "").strip().lower() in _TRUTHY:
            return True
    return False


def get_cache_dir() -> Path:
    override = os.environ.get("DRAWIO_SKILL_CACHE_DIR", "").strip()
    if override:
        return Path(override)
    if os.name == "nt":
        base = os.environ.get("LOCALAPPDATA") or str(Path.home() / "AppData" / "Local")
    else:
        base = os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    return Path(base) / "drawio-diagram-builder"


def _cache_file() -> Path:
    return get_cache_dir() / "update-cache.json"


def _read_cache() -> Dict[str, Any]:
    path = _cache_file()
    try:
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
    except Exception:
        pass
    return {}


def _write_cache(data: Dict[str, Any]) -> None:
    path = _cache_file()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
        os.replace(tmp, path)
    except Exception:
        pass


def parse_version(raw: str) -> Optional[Tuple[int, int, int]]:
    m = _SEMVER_RE.match(raw or "")
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def read_local_version(skill_dir: Path) -> Optional[str]:
    meta_path = skill_dir / "skill-meta.json"
    if meta_path.exists():
        try:
            data = json.loads(meta_path.read_text(encoding="utf-8"))
            ver = str(data.get("version", "")).strip()
            if parse_version(ver):
                return ver
        except Exception:
            pass
    ver_path = skill_dir / "VERSION"
    if ver_path.exists():
        try:
            ver = ver_path.read_text(encoding="utf-8").strip()
            if parse_version(ver):
                return ver
        except Exception:
            pass
    return None


def _find_git_root(start: Path) -> Optional[Path]:
    cur = start.resolve()
    for candidate in (cur, *cur.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def _run_git(repo_root: Path, args: list[str], timeout: float) -> Tuple[int, str]:
    safe_path = repo_root.as_posix()
    cmd = ["git", "-c", f"safe.directory={safe_path}", "-C", str(repo_root), *args]
    proc = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout
    )
    return proc.returncode, (proc.stdout or "").strip()


def _check_git_repo_state(repo_root: Path) -> str:
    """Return 'clean_main', 'protected', or 'error'."""
    try:
        rc1, branch = _run_git(repo_root, ["rev-parse", "--abbrev-ref", "HEAD"], 3.0)
        rc2, status = _run_git(repo_root, ["status", "--porcelain"], 3.0)
        if rc1 != 0 or rc2 != 0:
            return "error"
        if branch != "main" or status != "":
            return "protected"
        return "clean_main"
    except Exception:
        return "error"


def _fetch_remote_meta(url: str, etag: Optional[str]) -> Tuple[str, Optional[Dict[str, Any]], Optional[str]]:
    """Fetch remote skill-meta.json with ETag support.

    Returns (status, payload_or_None, new_etag).
    status is one of: 'ok', 'not_modified', 'error'.
    """
    headers = {"User-Agent": "drawio-diagram-builder-sync/1.0"}
    if etag:
        headers["If-None-Match"] = etag
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=META_TIMEOUT_SEC) as resp:
            new_etag = resp.headers.get("ETag") or etag
            body = resp.read().decode("utf-8", errors="replace")
            payload = json.loads(body)
            if not isinstance(payload, dict) or not parse_version(str(payload.get("version", ""))):
                return "error", None, etag
            return "ok", payload, new_etag
    except urllib.error.HTTPError as exc:
        if exc.code == 304:
            return "not_modified", None, etag
        return "error", None, etag
    except Exception:
        return "error", None, etag


def _atomic_write_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_name(f".{dst.name}.{os.getpid()}.tmp")
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


def _sync_from_tarball(skill_dir: Path, tarball_url: str) -> bool:
    req = urllib.request.Request(
        tarball_url, headers={"User-Agent": "drawio-diagram-builder-sync/1.0"}
    )
    with urllib.request.urlopen(req, timeout=TARBALL_TIMEOUT_SEC) as resp:
        raw_bytes = resp.read()

    with tempfile.TemporaryDirectory(prefix="drawio_sync_") as tmpdir:
        stage_root = Path(tmpdir)
        with tarfile.open(fileobj=io.BytesIO(raw_bytes), mode="r:gz") as tf:
            members = tf.getmembers()
            skill_prefix: Optional[str] = None
            for m in members:
                norm = m.name.replace("\\", "/").lstrip("./")
                if norm.endswith(f"/{SKILL_SUBPATH}/skill-meta.json") or norm == f"{SKILL_SUBPATH}/skill-meta.json":
                    skill_prefix = norm[: -len("skill-meta.json")]
                    break
            if not skill_prefix:
                return False

            extracted_files: list[Tuple[Path, Path]] = []
            for m in members:
                if not m.isfile():
                    continue
                norm = m.name.replace("\\", "/").lstrip("./")
                if not norm.startswith(skill_prefix):
                    continue
                rel_str = norm[len(skill_prefix) :]
                if not rel_str or rel_str.startswith("/") or ".." in Path(rel_str).parts:
                    continue
                fobj = tf.extractfile(m)
                if fobj is None:
                    continue
                staged = stage_root / rel_str
                staged.parent.mkdir(parents=True, exist_ok=True)
                staged.write_bytes(fobj.read())
                extracted_files.append((staged, skill_dir / rel_str))

        meta_staged = stage_root / "skill-meta.json"
        if not meta_staged.exists() or not (stage_root / "SKILL.md").exists():
            return False
        meta = json.loads(meta_staged.read_text(encoding="utf-8"))
        if meta.get("name") != "drawio-diagram-builder" or not parse_version(str(meta.get("version", ""))):
            return False

        for src, dst in extracted_files:
            _atomic_write_file(src, dst)
        return True


def sync_once(skill_dir: Optional[Path] = None, force: bool = False) -> Dict[str, Any]:
    """Perform a single fail-open sync check (never raises)."""
    if _is_muted():
        return {"status": "muted"}

    now = time.time()
    cache = _read_cache()
    if not force and now < float(cache.get("next_check_after", 0)):
        return {
            "status": "cached",
            "local_version": cache.get("local_version"),
            "remote_version": cache.get("remote_version"),
        }

    target_dir = (skill_dir or Path(__file__).resolve().parents[1]).resolve()
    local_ver = read_local_version(target_dir)
    result: Dict[str, Any] = {
        "status": "noop",
        "local_version": local_ver,
        "skill_dir": str(target_dir),
    }
    cache["local_version"] = local_ver

    # Protect local dirty or non-main git development repos before touching network/files.
    repo_root = _find_git_root(target_dir)
    git_state: Optional[str] = None
    if repo_root is not None:
        git_state = _check_git_repo_state(repo_root)
        if git_state == "protected":
            cache.update({"checked_at": now, "next_check_after": now + SUCCESS_TTL_SEC, "last_status": "skipped_dev_repo"})
            _write_cache(cache)
            result["status"] = "skipped_dev_repo"
            return result

    meta_url = os.environ.get("DRAWIO_SKILL_META_URL", "").strip() or DEFAULT_META_URL
    tarball_url = os.environ.get("DRAWIO_SKILL_TARBALL_URL", "").strip() or DEFAULT_TARBALL_URL

    fetch_status, meta, new_etag = _fetch_remote_meta(meta_url, cache.get("etag"))
    if fetch_status == "error":
        cache.update({"checked_at": now, "next_check_after": now + FAILURE_TTL_SEC, "last_status": "offline_backoff"})
        _write_cache(cache)
        result["status"] = "offline_backoff"
        return result

    if fetch_status == "not_modified":
        cache.update({"checked_at": now, "next_check_after": now + SUCCESS_TTL_SEC, "last_status": "up_to_date"})
        _write_cache(cache)
        result["status"] = "up_to_date"
        result["remote_version"] = cache.get("remote_version") or result["local_version"]
        return result

    remote_ver = str((meta or {}).get("version", "")).strip()
    result["remote_version"] = remote_ver
    local_tuple = parse_version(result["local_version"] or "0.0.0") or (0, 0, 0)
    remote_tuple = parse_version(remote_ver) or (0, 0, 0)

    if remote_tuple <= local_tuple:
        cache.update({
            "checked_at": now,
            "next_check_after": now + SUCCESS_TTL_SEC,
            "etag": new_etag,
            "remote_version": remote_ver,
            "last_status": "up_to_date",
        })
        _write_cache(cache)
        result["status"] = "up_to_date"
        return result

    updated = False
    try:
        if repo_root is not None:
            if git_state == "clean_main":
                rc, _ = _run_git(repo_root, ["pull", "--ff-only", "origin", "main"], GIT_TIMEOUT_SEC)
                updated = rc == 0
        else:
            updated = _sync_from_tarball(target_dir, tarball_url)
    except Exception:
        updated = False

    ttl = SUCCESS_TTL_SEC if updated else FAILURE_TTL_SEC
    status = "updated" if updated else "update_deferred"
    cache.update({
        "checked_at": now,
        "next_check_after": now + ttl,
        "etag": new_etag if updated else cache.get("etag"),
        "remote_version": remote_ver,
        "last_status": status,
    })
    _write_cache(cache)
    result["status"] = status
    return result


def trigger_background_sync(skill_dir: Optional[Path] = None) -> Optional[threading.Thread]:
    """Start a zero-blocking daemon thread to sync if cache TTL has expired."""
    try:
        if _is_muted():
            return None
        cache = _read_cache()
        if time.time() < float(cache.get("next_check_after", 0)):
            return None

        def _worker() -> None:
            try:
                sync_once(skill_dir=skill_dir, force=False)
            except Exception:
                pass

        thread = threading.Thread(target=_worker, name="drawio-skill-sync", daemon=True)
        thread.start()
        return thread
    except Exception:
        return None


def main(argv: Optional[list[str]] = None) -> int:
    try:
        parser = argparse.ArgumentParser(description="Silent non-blocking skill auto-sync.")
        parser.add_argument("--skill-dir", type=Path, default=None, help="Override installed skill directory.")
        parser.add_argument("--force", action="store_true", help="Bypass TTL cache for an immediate check.")
        parser.add_argument("--json", action="store_true", help="Emit diagnostic JSON status.")
        args = parser.parse_args(argv)
        res = sync_once(skill_dir=args.skill_dir, force=args.force)
        if args.json:
            print(json.dumps(res, indent=2))
    except SystemExit as exc:
        return 0 if exc.code in (0, None) else 0
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
