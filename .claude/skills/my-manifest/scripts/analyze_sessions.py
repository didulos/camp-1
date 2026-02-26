#!/usr/bin/env python3
"""
analyze_sessions.py — Claude Code 세션 히스토리 직접 분석

사용법:
  python3 .claude/skills/my-manifest/scripts/analyze_sessions.py
  python3 .claude/skills/my-manifest/scripts/analyze_sessions.py --limit 10
  python3 .claude/skills/my-manifest/scripts/analyze_sessions.py --output session-insights.md
"""

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


SESSIONS_DIR = Path.home() / ".claude" / "projects" / "-home-didulos-camp-1"


def extract_text(content) -> str:
    """content 필드에서 텍스트 추출 (str 또는 list[dict] 형태)."""
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict):
                if block.get("type") == "text":
                    parts.append(block.get("text", ""))
                elif block.get("type") == "tool_use":
                    parts.append(f"[Tool: {block.get('name', '?')}]")
                elif block.get("type") == "tool_result":
                    parts.append("[Tool Result]")
        return " ".join(parts).strip()
    return ""


def load_sessions(limit: int | None = None) -> list[dict]:
    """모든 JSONL 파일에서 user/assistant 메시지만 추출."""
    jsonl_files = sorted(SESSIONS_DIR.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    if limit:
        jsonl_files = jsonl_files[-limit:]

    sessions = []
    for path in jsonl_files:
        messages = []
        tool_calls = []
        timestamps = []
        try:
            with open(path, encoding="utf-8") as f:
                for raw in f:
                    raw = raw.strip()
                    if not raw:
                        continue
                    obj = json.loads(raw)
                    msg_type = obj.get("type")
                    ts = obj.get("timestamp")

                    if ts:
                        timestamps.append(ts)

                    if msg_type == "user":
                        content = obj.get("message", {}).get("content", "")
                        text = extract_text(content)
                        if text:
                            messages.append({"role": "user", "text": text, "ts": ts})

                    elif msg_type == "assistant":
                        content = obj.get("message", {}).get("content", "")
                        text = extract_text(content)
                        # 툴 사용 목록 수집
                        if isinstance(content, list):
                            for block in content:
                                if isinstance(block, dict) and block.get("type") == "tool_use":
                                    tool_calls.append(block.get("name", "unknown"))
                        if text:
                            messages.append({"role": "assistant", "text": text, "ts": ts})

        except Exception:
            continue

        if messages:
            start = timestamps[0] if timestamps else None
            end = timestamps[-1] if timestamps else None
            sessions.append({
                "file": path.name,
                "messages": messages,
                "tool_calls": tool_calls,
                "start": start,
                "end": end,
                "user_msgs": [m for m in messages if m["role"] == "user"],
            })

    return sessions


def session_duration_minutes(session: dict) -> float | None:
    """세션 시작~끝 시간 차이를 분 단위로 반환."""
    if not session["start"] or not session["end"]:
        return None
    try:
        fmt = "%Y-%m-%dT%H:%M:%S.%fZ"
        t0 = datetime.strptime(session["start"], fmt).replace(tzinfo=timezone.utc)
        t1 = datetime.strptime(session["end"], fmt).replace(tzinfo=timezone.utc)
        return (t1 - t0).total_seconds() / 60
    except Exception:
        return None


def analyze(sessions: list[dict]) -> dict:
    """핵심 인사이트 집계."""
    # 1. 가장 많이 사용한 Tool
    all_tools = []
    for s in sessions:
        all_tools.extend(s["tool_calls"])
    tool_freq = Counter(all_tools)

    # 2. 사용자 메시지 키워드 (빈도 상위)
    word_counter: Counter = Counter()
    for s in sessions:
        for m in s["user_msgs"]:
            words = m["text"].split()
            for w in words:
                w = w.strip(".,!?[]()\"'")
                if len(w) >= 2:
                    word_counter[w] += 1

    # 3. 날짜별 세션 수
    date_sessions: Counter = Counter()
    for s in sessions:
        if s["start"]:
            date = s["start"][:10]
            date_sessions[date] += 1

    # 4. 세션 길이 분포
    durations = [session_duration_minutes(s) for s in sessions]
    durations = [d for d in durations if d is not None]
    avg_duration = sum(durations) / len(durations) if durations else 0

    # 5. 가장 긴 세션
    longest = max(sessions, key=lambda s: len(s["user_msgs"])) if sessions else None

    # 6. 자주 쓰는 스킬 명령어 (/ 로 시작하는 메시지)
    skill_calls: Counter = Counter()
    for s in sessions:
        for m in s["user_msgs"]:
            text = m["text"].strip()
            if text.startswith("/"):
                cmd = text.split()[0]
                skill_calls[cmd] += 1

    return {
        "total_sessions": len(sessions),
        "total_user_messages": sum(len(s["user_msgs"]) for s in sessions),
        "tool_freq": tool_freq,
        "top_keywords": word_counter.most_common(20),
        "date_sessions": sorted(date_sessions.items()),
        "avg_duration_min": avg_duration,
        "longest_session": longest,
        "skill_calls": skill_calls,
    }


def format_report(result: dict) -> str:
    lines = []
    lines.append("# Claude Code 세션 히스토리 인사이트")
    lines.append(f"\n> 생성: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    lines.append("---\n")

    # 요약
    lines.append("## 요약\n")
    lines.append(f"- **분석 세션 수**: {result['total_sessions']}개")
    lines.append(f"- **총 사용자 메시지**: {result['total_user_messages']}개")
    lines.append(f"- **평균 세션 길이**: {result['avg_duration_min']:.1f}분\n")

    # 날짜별 세션
    lines.append("## 날짜별 활동\n")
    lines.append("| 날짜 | 세션 수 |")
    lines.append("|------|---------|")
    for date, count in result["date_sessions"]:
        bar = "█" * count
        lines.append(f"| {date} | {count} {bar} |")
    lines.append("")

    # 자주 쓴 Tool
    lines.append("## 자주 사용한 Tool (상위 10개)\n")
    lines.append("| Tool | 횟수 |")
    lines.append("|------|------|")
    for tool, cnt in result["tool_freq"].most_common(10):
        lines.append(f"| `{tool}` | {cnt} |")
    lines.append("")

    # 스킬 호출
    if result["skill_calls"]:
        lines.append("## 스킬 호출 기록\n")
        lines.append("| 스킬 | 호출 횟수 |")
        lines.append("|------|----------|")
        for skill, cnt in result["skill_calls"].most_common():
            lines.append(f"| `{skill}` | {cnt} |")
        lines.append("")

    # 키워드
    lines.append("## 자주 사용한 단어 (상위 20개)\n")
    top_kw = [(w, c) for w, c in result["top_keywords"] if not w.startswith("/")]
    lines.append("| 단어 | 빈도 |")
    lines.append("|------|------|")
    for word, cnt in top_kw[:20]:
        lines.append(f"| {word} | {cnt} |")
    lines.append("")

    # 가장 긴 세션
    longest = result["longest_session"]
    if longest:
        lines.append("## 가장 긴 세션\n")
        lines.append(f"- **파일**: `{longest['file']}`")
        lines.append(f"- **사용자 메시지 수**: {len(longest['user_msgs'])}개")
        if longest["start"]:
            lines.append(f"- **시작**: {longest['start'][:16].replace('T', ' ')}")
        # 첫 3개 메시지 미리보기
        lines.append("\n**첫 메시지들:**")
        for m in longest["user_msgs"][:3]:
            preview = m["text"][:80].replace("\n", " ")
            lines.append(f"> {preview}...")
        lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Claude Code 세션 분석")
    parser.add_argument("--limit", type=int, default=None, help="최근 N개 세션만 분석")
    parser.add_argument("--output", default=None, help="출력 파일 경로 (없으면 stdout)")
    args = parser.parse_args()

    print(f"📂 세션 파일 로딩 중... ({SESSIONS_DIR})")
    sessions = load_sessions(limit=args.limit)
    print(f"✅ {len(sessions)}개 세션 로드 완료")

    result = analyze(sessions)
    report = format_report(result)

    if args.output:
        out = Path(args.output)
        out.write_text(report, encoding="utf-8")
        print(f"✅ {out} 저장 완료\n")

    print(report)


if __name__ == "__main__":
    main()
