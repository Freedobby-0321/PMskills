#!/usr/bin/env python3
"""pm-planner 배포 파일(dist/pm-planner.zip, .skill)을 만든다. 실행: python3 scripts/build_dist.py"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / ".claude" / "skills" / "pm-planner"
DIST = ROOT / "dist"


def main():
    files = sorted(
        p for p in SKILL.rglob("*")
        if p.is_file() and p.suffix != ".pyc" and p.name != ".DS_Store"
    )
    DIST.mkdir(exist_ok=True)
    for suffix in ("zip", "skill"):
        out = DIST / f"pm-planner.{suffix}"
        with zipfile.ZipFile(out, "w") as archive:
            for path in files:
                # 시각을 고정해 내용이 같으면 파일도 같게 만든다
                info = zipfile.ZipInfo(path.relative_to(SKILL.parent).as_posix(), (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes())
        print(f"{out.relative_to(ROOT)}: 파일 {len(files)}개, {out.stat().st_size:,}바이트")


if __name__ == "__main__":
    main()
