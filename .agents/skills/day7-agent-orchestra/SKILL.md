---
name: day7-agent-orchestra
description: AI Native Camp Day 7 에이전트 오케스트레이션. 병렬 서브에이전트 체험 → 팀 스킬 제작 → PRD 기반 에이전트 실행 → 커뮤니티 공유까지 AI Native 워크플로우의 정점을 경험한다. "7일차", "Day 7", "에이전트", "오케스트레이션", "팀 스폰" 요청에 사용.
---

# Day 7: 에이전트를 지휘하라

> "나는 팀장, AI는 팀원"

7일간 만든 스킬들을 에이전트 팀으로 연결하는 캠프의 최종 클라이맥스.

---

## 소요 시간

| Block | 주제 | 시간 |
|-------|------|------|
| 0 | 오리엔테이션 + 환경 체크 | ~5분 |
| 1 | 서브에이전트 체험 | ~20분 |
| 2 | 팀 스킬 제작 (my-team-X) | ~30분 |
| 3 | PRD 기반 에이전트 실행 | ~20분 |
| 4 | 3분 시연 공유 + 수료 선언 | ~15분 |
| **합계** | | **~90분** |

---

## 실행 흐름

```
[Block 0] 환경 체크 + 개념 소개
     ↓
[Block 1] 서브에이전트 EXPLAIN → EXECUTE → QUIZ
     ↓
[Block 2] TeamCreate 기반 my-team-X 스킬 제작
     ↓
[Block 3] PRD 스킬 에이전트 파이프라인 실행
     ↓
[Block 4] 공유 + 수료 선언
```

---

## 시작

스킬이 호출되면 **Block 0부터 순서대로** 진행한다.

📖 공식 문서: https://docs.anthropic.com/en/docs/claude-code/agents-overview

환경 체크를 먼저 실행하고, Block 0 → Block 1 → Block 2 → Block 3 → Block 4 순서로 진행한다. 각 블록은 참가자의 실행 완료를 기다린 후 다음으로 넘어간다.

---

## STOP PROTOCOL

```
┌─ Phase A (Turn 1) ────────────────────────────────┐
│  📖 공식 문서 URL 출력                             │
│  EXPLAIN: 개념 설명 + 비유                         │
│  EXECUTE: 실습 명령/프롬프트 안내                  │
│  ⛔ AskUserQuestion 호출 금지                      │
│  👆 "위 내용을 직접 실행해보세요. 완료되면 알려주세요." │
└────────────────────────────────────────────────────┘
         ↓ (참가자 실행 완료 후 다음 턴)
┌─ Phase B (Turn 2) ────────────────────────────────┐
│  QUIZ: AskUserQuestion으로 이해 확인               │
│  정답/오답 피드백 제공                              │
│  다음 블록으로 안내                                 │
└────────────────────────────────────────────────────┘
```

**절대 금지:**
- Phase A에서 AskUserQuestion 호출 (퀴즈를 설명과 같은 턴에 내는 것)
- Phase A와 Phase B를 한 턴에 합치는 것
- EXECUTE 없이 EXPLAIN → QUIZ로 바로 넘어가는 것
- 참가자 실행 전에 다음 블록으로 진행하는 것

---

## Block 0: 오리엔테이션

@references/block0-orientation.md

## Block 1: 서브에이전트 체험

@references/block1-subagent.md

## Block 2: 팀 스킬 제작

@references/block2-team-skill.md

## Block 3: PRD 에이전트 실행

@references/block3-prd-agent.md

## Block 4: 공유 + 수료

@references/block4-share-and-graduate.md
