#!/usr/bin/env python3
"""
generate_manifest.py — camp-1 진행 현황 MANIFEST.md 자동 생성

사용법:
  python .claude/skills/my-manifest/scripts/generate_manifest.py
  python .claude/skills/my-manifest/scripts/generate_manifest.py --output MANIFEST.md
"""

import argparse
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent.parent.parent  # camp-1/
SKILLS_DIR = ROOT / ".claude" / "skills"
REQUIREMENTS_DIR = ROOT / "requirements"
SYNC_DIR = ROOT / "sync"

DAY_SKILLS = [
    ("Day 1", ["day1-onboarding", "day1-test-skill"]),
    ("Day 2", ["day2-create-context-sync-skill", "day2-supplement-mcp"]),
    ("Day 3", ["day3-clarify"]),
    ("Day 4", ["day4-wrap-and-analyze"]),
    ("Day 5", ["day5-fetch-and-digest"]),
    ("Day 6", ["day6-prd-submit"]),
    ("Day 7", []),
]


def check_skill(name: str) -> bool:
    return (SKILLS_DIR / name).exists()


def find_review(day_num: int) -> str | None:
    """review-dayN.md 파일 존재 여부 확인. 있으면 파일명, 없으면 None."""
    path = REQUIREMENTS_DIR / f"review-day{day_num}.md"
    return path.name if path.exists() else None


def get_my_skills() -> list[str]:
    if not SKILLS_DIR.exists():
        return []
    return sorted(
        d.name for d in SKILLS_DIR.iterdir()
        if d.is_dir() and d.name.startswith("my-")
    )


def get_sync_files() -> list[Path]:
    if not SYNC_DIR.exists():
        return []
    return sorted(SYNC_DIR.glob("*-context-sync.md"))


def get_other_docs() -> list[str]:
    if not REQUIREMENTS_DIR.exists():
        return []
    all_files = sorted(REQUIREMENTS_DIR.glob("*.md"))
    return [f.name for f in all_files if not f.name.startswith("review-day")]


def generate() -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = []

    lines.append("# Camp-1 진행 현황 MANIFEST")
    lines.append("")
    lines.append(f"> 생성: {now}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ── 커리큘럼 스킬 ──
    lines.append("## 커리큘럼 스킬 (Day 1-7)")
    lines.append("")
    lines.append("| Day | 스킬 설치 | 리뷰 파일 |")
    lines.append("|-----|----------|----------|")

    review_done = 0
    for i, (day_label, skill_names) in enumerate(DAY_SKILLS, start=1):
        # 스킬 설치 상태
        if not skill_names:
            skill_status = "❌ 미설치"
        elif all(check_skill(s) for s in skill_names):
            skill_status = f"✅ {', '.join(skill_names)}"
        else:
            installed = [s for s in skill_names if check_skill(s)]
            skill_status = f"⚠️ {', '.join(installed)} (일부)"

        # 리뷰 파일 상태
        review_file = find_review(i)
        if review_file:
            review_status = f"✅ {review_file}"
            review_done += 1
        else:
            review_status = "❌ 없음"

        lines.append(f"| {day_label} | {skill_status} | {review_status} |")

    review_pct = int(review_done / len(DAY_SKILLS) * 100)
    lines.append("")
    lines.append(f"**리뷰 완성도**: {review_done}/{len(DAY_SKILLS)} ({review_pct}%)")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ── 나만의 스킬 ──
    my_skills = get_my_skills()
    lines.append("## 나만의 스킬 (My Skills)")
    lines.append("")
    if my_skills:
        for s in my_skills:
            lines.append(f"- ✅ {s}")
    else:
        lines.append("> 없음")
    lines.append("")
    lines.append(f"**총 {len(my_skills)}개**")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ── Context Sync 기록 ──
    sync_files = get_sync_files()
    lines.append("## Context Sync 기록")
    lines.append("")
    if sync_files:
        lines.append("| 날짜 | 파일 |")
        lines.append("|------|------|")
        for f in sync_files:
            date_str = f.name[:10]
            lines.append(f"| {date_str} | {f.name} |")
        lines.append("")
        last_sync = sync_files[-1].name[:10]
        last_date = datetime.strptime(last_sync, "%Y-%m-%d")
        days_ago = (datetime.now() - last_date).days
        ago_str = "오늘" if days_ago == 0 else f"{days_ago}일 전"
        lines.append(f"**마지막 sync**: {last_sync} ({ago_str})")
    else:
        lines.append("> sync 파일 없음")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ── 기타 문서 ──
    other_docs = get_other_docs()
    lines.append("## 기타 문서 (requirements/)")
    lines.append("")
    if other_docs:
        for d in other_docs:
            lines.append(f"- {d}")
    else:
        lines.append("> 없음")
    lines.append("")
    lines.append(f"**총 {len(other_docs)}개**")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Camp-1 MANIFEST.md 생성")
    parser.add_argument(
        "--output", default="MANIFEST.md",
        help="출력 파일 경로 (기본: MANIFEST.md)"
    )
    parser.add_argument(
        "--print", action="store_true",
        help="파일 저장 없이 stdout으로 출력"
    )
    args = parser.parse_args()

    content = generate()

    if args.print:
        print(content)
    else:
        out_path = ROOT / args.output
        out_path.write_text(content, encoding="utf-8")
        print(f"✅ {out_path} 생성 완료")
        print(content)


if __name__ == "__main__":
    main()
