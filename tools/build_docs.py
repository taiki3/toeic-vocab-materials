#!/usr/bin/env python3
# SPDX-FileCopyrightText: toeic-vocab-materials contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Generate the per-source provenance cards and the attribution files from sources.json.

sources.json is the single source of truth for what was collected, from where,
under which licence and with which checksum.  This script derives from it:

    sources/<id>/SOURCE.md   provenance card for each source (licence evidence, files, credit line)
    ATTRIBUTION.md           credit lines for everything in the collection
    REUSE.toml               machine-readable licence annotations (https://reuse.software)
    README.md                the table between the BEGIN/END SOURCES TABLE markers

Usage:
    python3 tools/build_docs.py           # rewrite the generated files
    python3 tools/build_docs.py --check   # exit 1 if any generated file is out of date

Only the Python standard library is used.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "sources.json"
BEGIN, END = "<!-- BEGIN SOURCES TABLE -->", "<!-- END SOURCES TABLE -->"
GENERATED = "このファイルは tools/build_docs.py が sources.json から生成します。直接編集しないでください。"

TIER_SHORT = {"A": "A 寛容", "B": "B 継承", "C": "C 同梱のみ"}
TIER_LONG = {
    "A": "A（寛容）— パブリックドメイン / CC0 / CC BY 4.0 / MIT・BSD・Apache-2.0 / WordNet 型。"
         "表示・通知を保てば GPLv3 の成果物に取り込める。",
    "B": "B（継承）— CC BY-SA 4.0。CC BY-SA 4.0 のままデータとして同梱する。"
         "改変物は CC BY-SA 4.0、または一方向互換により GPLv3（バージョン3のみ）で公開できる。",
    "C": "C（同梱のみ）— 再配布・改変は可能だが GPL には取り込めない（CC BY 2.x/3.0、CC BY-SA 2.x/3.0、独自の利用条件など）。"
         "元のライセンスのまま独立したディレクトリとして置く。",
}
ROLE_JA = {
    "core": "中核",
    "supplement": "補助",
    "reference": "参照のみ",
}
ROLE_LONG = {
    "core": "中核 — 単語帳・例文づくりの土台として推奨。",
    "supplement": "補助 — 必要に応じて組み合わせる。",
    "reference": "参照のみ — 品質または来歴に留保があるため、そのまま製品に入れず、照合や着想に使う。",
}
CATEGORY_JA = {
    "wordlist": "単語リスト",
    "community": "コミュニティ派生データ（和訳・例文つき）",
    "gloss": "英和・語義",
    "sentences": "例文・文章",
    "phrases": "熟語・コロケーション",
    "level": "レベル・頻度",
    "pron": "発音",
    "morph": "活用・見出し語化・綴り",
    "thesaurus": "類義語・語彙関係",
}
CATEGORY_ORDER = list(CATEGORY_JA)


def human(n: int) -> str:
    if n >= 1 << 30:
        return f"{n / (1 << 30):.1f} GB"
    if n >= 1 << 20:
        return f"{n / (1 << 20):.1f} MB"
    if n >= 1 << 10:
        return f"{n / (1 << 10):.0f} KB"
    return f"{n} B"


def bundled_files(src: dict) -> list[dict]:
    return [f for f in src.get("files", []) if not f.get("on_demand")]


def on_demand_files(src: dict) -> list[dict]:
    return [f for f in src.get("files", []) if f.get("on_demand")]


def md_text(text: str) -> str:
    """Escape plain manifest text so that Markdown shows it literally.

    Outside `code spans`, a lone asterisk (as in "O*NET") would start emphasis and "<word>" would be
    swallowed as an HTML tag.  Double asterisks are kept, so **bold** still works in notes.
    """
    parts = text.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"(?<!\*)\*(?!\*)", r"\\*", parts[i].replace("<", "&lt;"))
    return "`".join(parts)


def md_cell(text: str) -> str:
    """md_text for use inside a table cell: one line, pipes escaped."""
    return md_text(text).replace("|", "\\|").replace("\n", " ")


def where(src: dict, f: dict) -> str:
    if not f.get("on_demand"):
        return "同梱"
    tags = ["要取得"]
    if f.get("mutable"):
        tags.append("随時更新")
    if f.get("manual"):
        tags.append("手動")
    return "・".join(tags)


def source_card(src: dict, retrieved: str) -> str:
    ev = src["license_evidence"]
    out = [
        f"# {md_text(src['title'])}",
        "",
        f"<!-- {GENERATED} -->",
        "",
        f"- **作者 / Authors**: {md_text(src['authors'])}",
        f"- **入手元 / Homepage**: <{src['homepage']}>",
        f"- **ライセンス / License**: {md_text(src['license_name'])} (`{src['license']}`)",
        f"- **区分 / Tier**: {TIER_LONG[src['tier']]}",
        f"- **位置づけ / Role**: {ROLE_LONG[src['role']]}",
        f"- **取得日 / Retrieved**: {src.get('retrieved', retrieved)}",
        "",
        md_text(src["summary_ja"]),
        "",
        "## ライセンスの根拠（一次情報からの引用）",
        "",
    ]
    for line in ev["quote"].splitlines():
        line = md_text(line)
        out.append("> " + ("\\" + line if line.startswith("#") else line) if line else ">")
    out += ["", f"出典: <{ev['url']}>（{ev.get('checked', retrieved)} 確認）", ""]
    out += ["## 帰属表示 / Attribution", "", md_text(src["attribution"]), ""]
    if src.get("notes_ja"):
        out += ["## 注意点", ""] + [f"- {md_text(n)}" for n in src["notes_ja"]] + [""]
    files = src.get("files", [])
    if files:
        out += ["## ファイル", ""]
        if bundled_files(src):
            out += ["同梱ファイルは原本を改変せずに収録しています（文字コード・改行も配布時のまま）。", ""]
        out += ["| ファイル | サイズ | 収録 | 内容 |", "|---|---:|---|---|"]
        for f in files:
            size = human(f["bytes"]) if f.get("bytes") else "—"
            out.append(f"| `{f['path']}` | {size} | {where(src, f)} | {md_cell(f.get('note', ''))} |")
        out += [""]
        if on_demand_files(src):
            out += [
                "「要取得」のファイルはリポジトリに含めていません。次のコマンドで `downloads/"
                f"{src['id']}/` に取得できます（「手動」はブラウザで取得）。",
                "",
                "```sh",
                f"python3 tools/fetch_sources.py --only {src['id']} --include-on-demand",
                "```",
                "",
            ]
        out += ["SHA-256 は `sources.json` に記録しています（`python3 tools/fetch_sources.py --verify` で照合）。", ""]
        out += ["<details><summary>取得元 URL</summary>", ""]
        out += [f"- `{f['path']}`: <{f['url']}>" for f in files]
        out += ["", "</details>", ""]
    return "\n".join(out)


def attribution_md(manifest: dict) -> str:
    out = [
        "# Attribution / 帰属表示",
        "",
        f"<!-- {GENERATED} -->",
        "",
        "This repository's own code and documentation are licensed under the GNU General Public License,",
        "version 3 or (at your option) any later version (see `LICENSE`). The third-party materials under",
        "`sources/` are **not** relicensed: each keeps the licence stated below and in its `SOURCE.md`, and the",
        "licence texts are in `LICENSES/`. The files are unmodified copies of the originals.",
        "",
        "このリポジトリ独自のコード・文書は GPL-3.0-or-later です。`sources/` 以下の第三者データは再ライセンスしておらず、",
        "それぞれ下記（および各 `SOURCE.md`）のライセンスに従います。ライセンス全文は `LICENSES/` にあります。",
        "収録ファイルは原本を改変していません。",
        "",
        "TOEIC is a registered trademark of ETS. This repository is not endorsed or approved by ETS.",
        "",
    ]
    by_cat: dict[str, list[dict]] = {}
    for src in manifest["sources"]:
        by_cat.setdefault(src["category"], []).append(src)
    for cat in CATEGORY_ORDER:
        if cat not in by_cat:
            continue
        out += [f"## {CATEGORY_JA[cat]}", ""]
        for src in by_cat[cat]:
            if bundled_files(src):
                location = f"`sources/{src['id']}/` (bundled)"
            else:
                location = f"not bundled; fetched on demand into `downloads/{src['id']}/`"
            out += [
                f"### {md_text(src['title'])}",
                "",
                f"- Location: {location}",
                f"- Licence: {md_text(src['license_name'])} (`{src['license']}`)",
                f"- Credit: {md_text(src['attribution'])}",
                "",
            ]
    return "\n".join(out)


def toml_str(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def reuse_groups(src: dict) -> dict[tuple[str, str], list[str]]:
    groups: dict[tuple[str, str], list[str]] = {}
    for f in bundled_files(src):
        key = (f.get("license", src["license"]), f.get("copyright", src["copyright"]))
        groups.setdefault(key, []).append(f"sources/{src['id']}/{f['path']}")
    return groups


def reuse_toml(manifest: dict) -> str:
    out = [
        f"# {GENERATED}",
        "# REUSE (https://reuse.software) annotations: which licence covers which path.",
        "version = 1",
        "",
        "[[annotations]]",
        'path = ["README.md", "ATTRIBUTION.md", "REUSE.toml", "sources.json", ".gitignore", ".gitattributes", '
        '"docs/**", "sources/*/SOURCE.md"]',
        'SPDX-FileCopyrightText = "toeic-vocab-materials contributors"',
        'SPDX-License-Identifier = "GPL-3.0-or-later"',
        "",
    ]
    for src in manifest["sources"]:
        for (license_id, holder), paths in reuse_groups(src).items():
            out += [
                "[[annotations]]",
                "path = [" + ", ".join(toml_str(p) for p in paths) + "]",
                'precedence = "override"',
                f"SPDX-FileCopyrightText = {toml_str(holder)}",
                f"SPDX-License-Identifier = {toml_str(license_id)}",
                "",
            ]
    return "\n".join(out)


def sources_table(manifest: dict) -> str:
    out = []
    by_cat: dict[str, list[dict]] = {}
    for src in manifest["sources"]:
        by_cat.setdefault(src["category"], []).append(src)
    for cat in CATEGORY_ORDER:
        if cat not in by_cat:
            continue
        out += [f"### {CATEGORY_JA[cat]}", "", "| ID | 内容 | ライセンス | 区分 | 位置づけ | 収録 |", "|---|---|---|---|---|---|"]
        for src in by_cat[cat]:
            b, d = bundled_files(src), on_demand_files(src)
            parts = []
            if b:
                parts.append(f"同梱 {len(b)} 件 ({human(sum(f.get('bytes', 0) for f in b))})")
            if d:
                parts.append(f"要取得 {len(d)} 件 ({human(sum(f.get('bytes', 0) for f in d))})")
            out.append(
                f"| [`{src['id']}`](sources/{src['id']}/SOURCE.md) | **{md_cell(src['title'])}**<br>"
                f"{md_cell(src['summary_ja'])} | {md_cell(src['license_name'])} | {TIER_SHORT[src['tier']]} | "
                f"{ROLE_JA[src['role']]} | {'<br>'.join(parts) or '—'} |"
            )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def render(manifest: dict) -> dict[Path, str]:
    retrieved = manifest["retrieved"]
    outputs: dict[Path, str] = {}
    for src in manifest["sources"]:
        outputs[ROOT / "sources" / src["id"] / "SOURCE.md"] = source_card(src, retrieved) + "\n"
    outputs[ROOT / "ATTRIBUTION.md"] = attribution_md(manifest) + "\n"
    outputs[ROOT / "REUSE.toml"] = reuse_toml(manifest) + "\n"
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        if BEGIN in text and END in text:
            head, rest = text.split(BEGIN, 1)
            _, tail = rest.split(END, 1)
            outputs[readme] = f"{head}{BEGIN}\n{sources_table(manifest)}{END}{tail}"
    return outputs


def validate(manifest: dict) -> list[str]:
    problems, seen = [], set()
    required = ["id", "title", "authors", "homepage", "category", "license", "license_name",
                "license_evidence", "tier", "role", "summary_ja", "attribution", "copyright"]
    for src in manifest["sources"]:
        sid = src.get("id", "?")
        problems += [f"{sid}: missing field {k!r}" for k in required if not src.get(k)]
        if sid in seen:
            problems.append(f"{sid}: duplicate id")
        seen.add(sid)
        if src.get("tier") not in TIER_LONG:
            problems.append(f"{sid}: tier must be one of {sorted(TIER_LONG)}")
        if src.get("role") not in ROLE_JA:
            problems.append(f"{sid}: role must be one of {sorted(ROLE_JA)}")
        if src.get("category") not in CATEGORY_JA:
            problems.append(f"{sid}: unknown category {src.get('category')!r}")
        paths = [f["path"] for f in src.get("files", [])]
        if len(paths) != len(set(paths)):
            problems.append(f"{sid}: duplicate file path")
        for f in bundled_files(src):
            if not f.get("sha256"):
                problems.append(f"{sid}/{f['path']}: bundled file has no sha256 (run fetch_sources.py --update-lock)")
            if not (ROOT / "sources" / sid / f["path"]).exists():
                problems.append(f"{sid}/{f['path']}: bundled file is missing on disk")
        for (license_id, _), _paths in reuse_groups(src).items():
            for part in license_id.replace("(", " ").replace(")", " ").split():
                if part in ("AND", "OR", "WITH"):
                    continue
                if not (ROOT / "LICENSES" / f"{part}.txt").exists():
                    problems.append(f"{sid}: LICENSES/{part}.txt is missing")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="do not write; fail if a generated file is stale")
    args = ap.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    problems = validate(manifest)
    if problems:
        print("sources.json problems:\n  " + "\n  ".join(dict.fromkeys(problems)), file=sys.stderr)
        return 1
    stale = []
    for path, text in render(manifest).items():
        if path.exists() and path.read_text(encoding="utf-8") == text:
            continue
        stale.append(path.relative_to(ROOT))
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    if args.check and stale:
        print("stale generated files:\n  " + "\n  ".join(map(str, stale)), file=sys.stderr)
        return 1
    print(f"{'checked' if args.check else 'wrote'} {len(manifest['sources'])} source cards; "
          f"{len(stale)} file(s) {'stale' if args.check else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
