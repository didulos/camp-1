# Day 3: Clarify — 설계 문서

> 작성일: 2026-02-22

## 개요

**스킬 이름**: `day3-clarify`
**주제**: 모호함을 명확함으로 — 3가지 Clarify 스킬 마스터
**소요 시간**: ~100분
**대상**: AI Native Camp 참가자 (비개발자)

## 학습 목표

1. 모호함의 3가지 유형을 구분하고 적절한 clarify 스킬을 선택할 수 있다
2. clarify:vague / clarify:unknown / clarify:metamedium 각각을 직접 실습한다
3. 나만의 clarify 스킬 4개(vague, unknown, metamedium, 통합)를 직접 만든다

## 핵심 내러티브 프레임워크

```
요구사항이 흐릿하다  →  clarify:vague      (WHAT이 불명확)
전략에 맹점이 있다   →  clarify:unknown    (WHAT을 모르는지 모른다)
방식 자체가 틀렸다   →  clarify:metamedium (HOW 자체를 바꿔야)
```

## 파일 구조

```
.claude/skills/day3-clarify/
├── SKILL.md
└── references/
    ├── block0-concept.md        # 모호함의 3가지 유형 + clarify 전체 개요
    ├── block1-vague.md          # 요구사항이 흐릿할 때 → clarify:vague
    ├── block2-unknown.md        # 전략에 맹점이 있을 때 → clarify:unknown
    ├── block3-metamedium.md     # 방식 자체를 바꿔야 할 때 → clarify:metamedium
    └── block4-integration.md   # 나만의 통합 clarify 스킬 만들기
```

## 블록별 설계

### Block 0 — 개념 이해 (~10분)

- **EXPLAIN**: 모호함 3가지 유형 프레임워크 + 실생활 예시 (소방안전관리자 업무 맥락)
- **EXECUTE**: `clarify:vague`로 실제 모호한 요청 하나 테스트 체험
- **QUIZ**: "이 상황엔 어떤 clarify를 써야 할까?" (3가지 시나리오 선택)
- **특이사항**: Phase B 퀴즈에서 3종 판단 기준을 확실히 심어준 뒤 Block 1로 이동

### Block 1 — clarify:vague (~25분)

- **EXPLAIN**: Hypotheses as Options 원리 + Phase 1~4 프로토콜 (요구사항 캡처 → 반복 질문 → Before/After 요약 → 저장)
- **EXECUTE**: `/clarify:vague` 직접 체험 → `.claude/skills/my-clarify-vague/SKILL.md` 작성
- **QUIZ**: "내 스킬의 options 설계에서 뭐가 빠졌나?" — 가설 기반 질문 설계 능력 점검
- **산출물**: `.claude/skills/my-clarify-vague/SKILL.md`

### Block 2 — clarify:unknown (~25분)

- **EXPLAIN**: Known/Unknown 4분면 프레임워크 + 전략 맹점이란 무엇인가
- **EXECUTE**: `/clarify:unknown` 직접 체험 → `.claude/skills/my-clarify-unknown/SKILL.md` 작성
- **QUIZ**: "이 상황은 vague인가 unknown인가?" — 두 스킬 구분 훈련
- **산출물**: `.claude/skills/my-clarify-unknown/SKILL.md`

### Block 3 — clarify:metamedium (~25분)

- **EXPLAIN**: Alan Kay의 metamedium 개념 + 내용(WHAT) vs 형식(HOW) 전환의 의미
- **EXECUTE**: `/clarify:metamedium` 직접 체험 → `.claude/skills/my-clarify-metamedium/SKILL.md` 작성
- **QUIZ**: "diminishing returns 상황 사례 식별" — 언제 형식 자체를 바꿔야 하는지 판단
- **산출물**: `.claude/skills/my-clarify-metamedium/SKILL.md`

### Block 4 — 통합 실습 (~15분)

- **EXPLAIN**: 3개 스킬을 하나로 묶는 판단 로직 설계 (상황 → 분기 → 해당 스킬 호출)
- **EXECUTE**: `.claude/skills/my-clarify/SKILL.md` 작성 (상황별 자동 추천 분기 포함)
- **QUIZ**: 종합 퀴즈 3문항 (3종 구분 + 실전 적용) + 마무리
- **산출물**: `.claude/skills/my-clarify/SKILL.md` (통합 스킬)

## 교수법 원칙

- **STOP PROTOCOL**: 기존 Day 1/2/4/5 패턴 동일하게 적용 (Phase A → Stop → Phase B)
- **해체하며 배우기**: 기존 clarify 스킬을 먼저 체험한 뒤 자신만의 버전을 만든다
- **점진적 통합**: Block 1~3에서 각각 만든 스킬이 Block 4에서 하나로 합쳐진다
- **실무 맥락**: 소방안전관리자 등 비개발자 업무 예시 사용

## 소요 시간 요약

| Block | 주제 | 예상 시간 |
|-------|------|-----------|
| 0 | 개념 이해 | ~10분 |
| 1 | clarify:vague 실습 + 만들기 | ~25분 |
| 2 | clarify:unknown 실습 + 만들기 | ~25분 |
| 3 | clarify:metamedium 실습 + 만들기 | ~25분 |
| 4 | 통합 스킬 완성 + 마무리 | ~15분 |
| **합계** | | **~100분** |

## 참가자 산출물

수업 후 참가자의 `.claude/skills/`에 생성되는 파일:
- `my-clarify-vague/SKILL.md`
- `my-clarify-unknown/SKILL.md`
- `my-clarify-metamedium/SKILL.md`
- `my-clarify/SKILL.md` (통합)
