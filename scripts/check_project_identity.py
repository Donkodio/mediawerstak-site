#!/usr/bin/env python3
"""Guard the MediaWerstak public and owning frontend identity.

The guard intentionally scans only active public HTML/JavaScript/CSS roots. Platform history,
receipts, backups, and archives can document retired addresses without making
them runtime routes.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


CANONICAL_DOMAIN = "mediawerstak.com"
FORBIDDEN_PROJECT_RE = re.compile(
    r"(?:\bzbsprice(?:\.(?:com|shop))?\b|заебись[\s_-]*прайс)",
    re.IGNORECASE,
)


def _frontend_files(root: Path) -> list[Path]:
    if not root.is_dir():
        return []
    return sorted(path for path in root.rglob("*") if path.is_file() and not path.name.startswith("._") and path.suffix.lower() in {".html", ".js", ".css"})


def check_project_identity(
    site_root: Path,
    runtime_frontend_root: Path | None = None,
) -> list[str]:
    """Return identity violations for the active public roots."""

    site_root = site_root.resolve()
    if runtime_frontend_root is None:
        runtime_frontend_root = site_root.parent / "mediawerstak-platform" / "static"
    runtime_frontend_root = runtime_frontend_root.resolve()

    errors: list[str] = []
    cname = site_root / "CNAME"
    if not cname.is_file():
        errors.append(f"missing canonical CNAME: {cname}")
    elif cname.read_text(encoding="utf-8").strip().lower() != CANONICAL_DOMAIN:
        actual = cname.read_text(encoding="utf-8").strip() or "<empty>"
        errors.append(
            f"CNAME must be {CANONICAL_DOMAIN!r}, found {actual!r}: {cname}"
        )

    roots = (("public site", site_root), ("runtime frontend", runtime_frontend_root))
    for label, root in roots:
        for html_path in _frontend_files(root):
            try:
                content = html_path.read_text(encoding="utf-8")
            except UnicodeDecodeError as exc:
                errors.append(f"cannot decode {label} frontend {html_path}: {exc}")
                continue
            if FORBIDDEN_PROJECT_RE.search(content):
                errors.append(
                    f"forbidden ZBSPrice identity reference in {label} HTML: {html_path}"
                )
    return errors


def assert_project_identity(
    site_root: Path,
    runtime_frontend_root: Path | None = None,
) -> None:
    errors = check_project_identity(site_root, runtime_frontend_root)
    if errors:
        raise RuntimeError("MediaWerstak project identity check failed:\n- " + "\n- ".join(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--site-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="public MediaWerstak site root",
    )
    parser.add_argument(
        "--runtime-frontend-root",
        type=Path,
        default=None,
        help="owning platform frontend root (defaults to ../mediawerstak-platform/static)",
    )
    args = parser.parse_args()
    errors = check_project_identity(args.site_root, args.runtime_frontend_root)
    if errors:
        print("MediaWerstak project identity check: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("MediaWerstak project identity check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
