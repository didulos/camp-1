#!/usr/bin/env python3
"""
history_insight.py — Claude Code 세션 히스토리 인사이트 추출기

출력 3섹션:
  1. 분석된 세션 수
  2. 추출된 인사이트
  3. 흥미로운 패턴

사용법:
  python3 .claude/skills/my-history-insight/scripts/history_insight.py
  python3 .claude/skills/my-history-insight/scripts/history_insight.py --scope current
  python3 .claude/skills/my-history-insight/scripts/history_insight.py --scope all
"""

import argparse
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


# 현재 프로젝트 세션 디렉토리 (camp-1 기준)
CURRENT_PROJECT_DIR = Path.home() / ".claude" / "projects" / "-home-didulos-camp-1"
ALL_PROJECTS_DIR = Path.home() / ".claude" / "projects"


def extract_text(content) -> str:
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return " ".join(parts).strip()
    return ""


def parse_jsonl(path: Path) -> dict:
    """JSONL 파일 하나에서 메시지·툴·타임스탬프를 추출."""
    user_messages = []
    tools_used = []
    timestamps = []
    total_lines = 0
    conversation_lines = 0

    try:
        with open(path, encoding="utf-8") as f:
            for raw in f:
                raw = raw.strip()
                if not raw:
                    continue
                total_lines += 1
                try:
                    obj = json.loads(raw)
                except json.JSONDecodeError:
                    continue

                ts = obj.get("timestamp")
                if ts:
                    timestamps.append(ts)

                msg_type = obj.get("type")

                if msg_type == "user":
                    conversation_lines += 1
                    content = obj.get("message", {}).get("content", "")
                    text = extract_text(content)
                    if text and not text.startswith("<"):  # XML 태그 제외
                        user_messages.append({"text": text, "ts": ts})

                elif msg_type == "assistant":
                    conversation_lines += 1
                    content = obj.get("message", {}).get("content", "")
                    if isinstance(content, list):
                        for block in content:
                            if isinstance(block, dict) and block.get("type") == "tool_use":
                                tools_used.append(block.get("name", "unknown"))

    except Exception:
        return {}

    if not user_messages and not tools_used:
        return {}

    return {
        "file": path.name,
        "user_messages": user_messages,
        "tools_used": tools_used,
        "timestamps": timestamps,
        "total_lines": total_lines,
        "conversation_lines": conversation_lines,
        "start": timestamps[0] if timestamps else None,
        "end": timestamps[-1] if timestamps else None,
    }


def duration_minutes(session: dict) -> float | None:
    if not session.get("start") or not session.get("end"):
        return None
    try:
        fmt = "%Y-%m-%dT%H:%M:%S.%fZ"
        t0 = datetime.strptime(session["start"], fmt).replace(tzinfo=timezone.utc)
        t1 = datetime.strptime(session["end"], fmt).replace(tzinfo=timezone.utc)
        return round((t1 - t0).total_seconds() / 60, 1)
    except Exception:
        return None


def load_sessions(scope: str) -> list[dict]:
    if scope == "current":
        dirs = [CURRENT_PROJECT_DIR] if CURRENT_PROJECT_DIR.exists() else []
    else:
        dirs = [d for d in ALL_PROJECTS_DIR.iterdir() if d.is_dir()] if ALL_PROJECTS_DIR.exists() else []

    sessions = []
    for d in dirs:
        for path in sorted(d.glob("*.jsonl"), key=lambda p: p.stat().st_mtime):
            s = parse_jsonl(path)
            if s:
                sessions.append(s)
    return sessions


def analyze(sessions: list[dict]) -> dict:
    # ── 기본 집계 ──
    total_user_msgs = sum(len(s["user_messages"]) for s in sessions)
    all_tools = [t for s in sessions for t in s["tools_used"]]
    tool_freq = Counter(all_tools)

    # 날짜별 세션 수
    date_counter: Counter = Counter()
    for s in sessions:
        if s.get("start"):
            date_counter[s["start"][:10]] += 1

    # 세션 길이
    durations = [duration_minutes(s) for s in sessions]
    durations_valid = [d for d in durations if d is not None]
    avg_dur = round(sum(durations_valid) / len(durations_valid), 1) if durations_valid else 0
    max_dur = max(durations_valid) if durations_valid else 0
    longest = max(sessions, key=lambda s: len(s["user_messages"])) if sessions else None

    # 대화 비율 (bytes 기준 대신 라인 기준)
    total_lines = sum(s["total_lines"] for s in sessions)
    conv_lines = sum(s["conversation_lines"] for s in sessions)
    conv_pct = round(conv_lines / total_lines * 100, 1) if total_lines else 0

    # ── 인사이트 추출 ──
    insights = []

    # 가장 활발한 날
    if date_counter:
        peak_date, peak_count = date_counter.most_common(1)[0]
        insights.append(f"가장 활발한 날: **{peak_date}** ({peak_count}개 세션)")

    # 평균 세션 길이
    insights.append(f"평균 세션 길이: **{avg_dur}분** (최장 {max_dur:.0f}분)")

    # 가장 많이 쓴 Tool 3개
    top3 = tool_freq.most_common(3)
    if top3:
        top3_str = ", ".join(f"`{t}` ({c}회)" for t, c in top3)
        insights.append(f"가장 많이 쓴 도구: {top3_str}")

    # 대화 비율
    insights.append(f"대화 vs 메타데이터 비율: 전체 {total_lines}줄 중 실제 대화 **{conv_pct}%**")

    # ── 흥미로운 패턴 ──
    patterns = []

    # Tool 사용 스타일
    bash_cnt = tool_freq.get("Bash", 0)
    read_cnt = tool_freq.get("Read", 0)
    task_cnt = tool_freq.get("Task", 0)
    if bash_cnt > read_cnt * 2:
        patterns.append(f"**실행 중심 스타일**: Bash({bash_cnt}회) > Read({read_cnt}회) — 코드를 읽기보다 직접 실행하는 워크플로우")
    if task_cnt > 10:
        patterns.append(f"**병렬 에이전트 활용**: Task 도구 {task_cnt}회 호출 — 서브에이전트 위임 습관이 형성됨")

    # 세션 집중도
    sorted_dates = sorted(date_counter.items())
    if len(sorted_dates) >= 2:
        max_gap = 0
        for i in range(1, len(sorted_dates)):
            d0 = datetime.strptime(sorted_dates[i - 1][0], "%Y-%m-%d")
            d1 = datetime.strptime(sorted_dates[i][0], "%Y-%m-%d")
            gap = (d1 - d0).days
            max_gap = max(max_gap, gap)
        if max_gap >= 3:
            patterns.append(f"**학습 공백 발생**: 최대 {max_gap}일 간격 — 연속성 유지를 위한 짧은 일일 세션 추천")

    # 가장 긴 세션 분석
    if longest:
        dur = duration_minutes(longest)
        dur_str = f"{dur:.0f}분" if dur else "시간 미상"
        patterns.append(f"**최장 집중 세션**: {longest['start'][:10] if longest.get('start') else '날짜 미상'} — "
                        f"사용자 메시지 {len(longest['user_messages'])}개 ({dur_str})")

    # AskUserQuestion 비율 → 대화형 스킬 활용도
    ask_cnt = tool_freq.get("AskUserQuestion", 0)
    if ask_cnt > 20:
        patterns.append(f"**대화형 스킬 활발 사용**: AskUserQuestion {ask_cnt}회 — 스킬 기반 학습이 주요 패턴")

    return {
        "total_sessions": len(sessions),
        "total_user_msgs": total_user_msgs,
        "date_counter": date_counter,
        "tool_freq": tool_freq,
        "avg_dur": avg_dur,
        "insights": insights,
        "patterns": patterns,
        "longest": longest,
    }


def render(result: dict, scope: str) -> str:
    scope_label = "현재 프로젝트 (camp-1)" if scope == "current" else "전체 Claude Code 세션"
    lines = []
    lines.append(f"# History Insight 분석 결과")
    lines.append(f"\n> 분석 범위: {scope_label}  |  생성: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
    lines.append("---\n")

    # ── 섹션 1: 분석된 세션 수 ──
    lines.append("## 1. 분석된 세션 수\n")
    lines.append(f"| 항목 | 값 |")
    lines.append(f"|------|-----|")
    lines.append(f"| 분석 세션 | **{result['total_sessions']}개** |")
    lines.append(f"| 총 사용자 메시지 | {result['total_user_msgs']}개 |")
    lines.append(f"| 평균 세션 길이 | {result['avg_dur']}분 |")
    lines.append("")
    lines.append("**날짜별 세션 분포:**")
    lines.append("")
    lines.append("| 날짜 | 세션 수 | 활동량 |")
    lines.append("|------|---------|--------|")
    for date, cnt in sorted(result["date_counter"].items()):
        bar = "█" * cnt
        lines.append(f"| {date} | {cnt} | {bar} |")
    lines.append("")

    # ── 섹션 2: 추출된 인사이트 ──
    lines.append("## 2. 추출된 인사이트\n")
    for i, insight in enumerate(result["insights"], 1):
        lines.append(f"{i}. {insight}")
    lines.append("")

    lines.append("**도구 사용 빈도 (상위 8개):**\n")
    lines.append("| Tool | 호출 횟수 |")
    lines.append("|------|----------|")
    for tool, cnt in result["tool_freq"].most_common(8):
        lines.append(f"| `{tool}` | {cnt} |")
    lines.append("")

    # ── 섹션 3: 흥미로운 패턴 ──
    lines.append("## 3. 흥미로운 패턴\n")
    if result["patterns"]:
        for pat in result["patterns"]:
            lines.append(f"- {pat}")
    else:
        lines.append("> 아직 세션이 적어 패턴을 추출하기 어렵습니다. 더 사용한 뒤 다시 실행해보세요.")
    lines.append("")
    lines.append("---\n")
    lines.append("> 더 자세한 분석이 필요하면 Claude에게 자유롭게 질문하세요.")
    lines.append("> 예: \"가장 긴 세션에서 무슨 작업을 했어?\", \"이 패턴을 바탕으로 워크플로우 개선 제안을 해줘\"")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Claude Code 세션 히스토리 인사이트")
    parser.add_argument(
        "--scope", choices=["current", "all"], default="current",
        help="분석 범위: current(현재 프로젝트) / all(전체 세션)"
    )
    parser.add_argument("--output", default=None, help="저장할 파일 경로 (없으면 stdout)")
    args = parser.parse_args()

    print(f"📂 세션 파일 로딩 중... (범위: {args.scope})")
    sessions = load_sessions(args.scope)
    print(f"✅ {len(sessions)}개 세션 분석 완료\n")

    result = analyze(sessions)
    report = render(result, args.scope)

    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print(f"✅ {args.output} 저장 완료\n")

    print(report)


if __name__ == "__main__":
    main()
