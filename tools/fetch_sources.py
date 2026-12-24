#!/usr/bin/env python3
# SPDX-FileCopyrightText: toeic-vocab-materials contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Manifest-driven downloader for the open vocabulary source materials.

Reads sources.json (in the repository root) and downloads the files it lists,
verifying (or recording) SHA-256 digests so that the collection is reproducible
and each file can be traced back to the URL it came from.

    sources/<id>/     files committed to the repository
    downloads/<id>/   files marked "on_demand": true (git-ignored; fetched only when asked)

Per-file flags in sources.json:
    "on_demand": true   too large, fast-changing or reference-only: not committed
    "mutable": true     the URL is rebuilt upstream (daily/weekly); a digest change is reported, not an error
    "manual": true      the host refuses scripted downloads; fetch it in a browser and place it at the path shown
    "ua": "curl"        send a plain (non-browser) User-Agent, which some download hosts require

Usage:
    python3 tools/fetch_sources.py                        # fetch committed files that are missing
    python3 tools/fetch_sources.py --include-on-demand    # also fetch the on-demand files
    python3 tools/fetch_sources.py --only ngsl-tsl        # one source (repeatable)
    python3 tools/fetch_sources.py --verify               # no downloads; check digests of files on disk
    python3 tools/fetch_sources.py --update-lock          # write digests/sizes of fetched files back to sources.json
    python3 tools/fetch_sources.py --force                # re-download (use with --update-lock to refresh mutable files)

Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "sources.json"
DEST = ROOT / "sources"
ON_DEMAND_DEST = ROOT / "downloads"
USER_AGENTS = {
    "browser": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
    "curl": "curl/8.5.0",
}


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download(url: str, dest: Path, user_agent: str, retries: int = 4) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".part")
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": user_agent, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=180) as resp, tmp.open("wb") as out:
                shutil.copyfileobj(resp, out, 1 << 20)
            os.replace(tmp, dest)
            return
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as err:
            last_err = err
            if isinstance(err, urllib.error.HTTPError) and err.code in (401, 403, 404, 410):
                break  # not transient
            time.sleep(2 ** (attempt + 1))
    tmp.unlink(missing_ok=True)
    raise RuntimeError(f"download failed: {url}: {last_err}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", action="append", default=[], metavar="ID", help="source id to process (repeatable)")
    ap.add_argument("--include-on-demand", action="store_true", help='also fetch files marked "on_demand": true')
    ap.add_argument("--verify", action="store_true", help="do not download; verify digests of files on disk")
    ap.add_argument("--update-lock", action="store_true", help="record sha256/bytes of fetched files in sources.json")
    ap.add_argument("--force", action="store_true", help="re-download even if the file exists")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds to wait between downloads (default 1.0)")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    known = {src["id"] for src in manifest["sources"]}
    unknown = [sid for sid in args.only if sid not in known]
    if unknown:
        print(f"unknown source id(s): {', '.join(unknown)}", file=sys.stderr)
        return 2

    failures: list[str] = []
    notices: list[str] = []
    changed = False
    for src in manifest["sources"]:
        sid = src["id"]
        if args.only and sid not in args.only:
            continue
        for f in src.get("files", []):
            rel = Path(f["path"])
            if rel.is_absolute() or ".." in rel.parts:
                failures.append(f"{sid}: unsafe path {f['path']!r}")
                continue
            on_demand = bool(f.get("on_demand"))
            dest = (ON_DEMAND_DEST if on_demand else DEST) / sid / rel
            label = f"{'downloads' if on_demand else 'sources'}/{sid}/{rel}"
            if not dest.exists():
                if on_demand and not args.include_on_demand:
                    continue
                if args.verify:
                    failures.append(f"{label}: missing")
                    continue
            if not args.verify and (args.force or not dest.exists()):
                if f.get("manual"):
                    notices.append(f"{label}: download it in a browser from {f['url']}")
                    continue
                try:
                    download(f["url"], dest, USER_AGENTS[f.get("ua", "browser")])
                    print(f"fetch   {label}")
                    time.sleep(args.delay)
                except RuntimeError as err:
                    failures.append(f"{label}: {err}")
                    continue
            if not dest.exists():
                continue
            digest, size = sha256_of(dest), dest.stat().st_size
            want = f.get("sha256")
            if want and want != digest and not args.update_lock:
                if f.get("mutable"):
                    notices.append(f"{label}: changed upstream since it was recorded (expected for this URL)")
                else:
                    failures.append(f"{label}: sha256 mismatch (got {digest}, manifest has {want})")
                continue
            if args.update_lock and (want != digest or f.get("bytes") != size):
                f["sha256"], f["bytes"] = digest, size
                changed = True
                print(f"lock    {label}")
            elif want:
                print(f"ok      {label}")

    if changed:
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"updated {MANIFEST.name}")
    for line in notices:
        print("note    " + line)
    if failures:
        print("\nFAILURES:", file=sys.stderr)
        for line in failures:
            print("  " + line, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
