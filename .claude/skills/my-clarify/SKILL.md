---
name: my-clarify
description: 상황을 보고 my-clarify-vague / my-clarify-unknown / my-clarify-metamedium 중 적합한 것을 추천하는 통합 스킬. "clarify", "모호해", "명확히", "어떻게 접근하지", "막막해" 요청에 사용.
---

# My Clarify — 통합 모호함 해결 스킬

## 3가지 clarify 스킬 한눈에 보기

| 스킬 | 언제 | 신호 |
|------|------|------|
| `my-clarify-vague` | 요청이 모호할 때 | "어디서부터 시작하지?" |
| `my-clarify-unknown` | 계획에 맹점이 있을 때 | "뭘 놓치고 있는 것 같아" |
| `my-clarify-metamedium` | 방식 자체를 바꿔야 할 때 | "열심히 해도 효과가 없어" |

---

## 판단 로직

```
상황 입력
    ↓
Q1: 이 요청에서 WHAT이 불명확한가?
    YES → my-clarify-vague
    NO  ↓
Q2: 계획은 있지만 놓친 것이 있을 것 같은가?
    YES → my-clarify-unknown
    NO  ↓
Q3: 같은 방법의 효과가 줄어들고 있는가?
    YES → my-clarify-metamedium
    NO  → 다시 상황 설명 요청
```

---

## 프로토콜

### Phase 1: 상황 파악

입력된 상황에서 핵심 신호를 파악한다:
- 요청/목표가 명확한가?
- 계획이 이미 존재하는가?
- 반복적인 방식이 효과를 잃고 있는가?

### Phase 2: 상황 진단 (AskUserQuestion)

3가지 질문으로 적합한 스킬을 찾는다.
**항상 AskUserQuestion을 사용한다 — 텍스트로 묻지 않는다.**

```
질문 1: 현재 상황 유형
  - 요청/지시를 받았는데 뭘 해야 할지 모른다 (→ vague)
  - 계획은 있는데 뭔가 빠진 느낌이다 (→ unknown)
  - 반복하는 방식인데 효과가 줄고 있다 (→ metamedium)
  - 잘 모르겠다 (→ 추가 질문)

질문 2: 모호함의 증상 (질문 1이 불명확할 때)
  - 어디서부터 시작해야 할지 모른다 (→ vague)
  - 뭘 모르는지 모르겠다 (→ unknown)
  - 더 잘하려 해도 안 된다 (→ metamedium)

질문 3: 원하는 결과
  - 명확한 스펙/할 일 목록 (→ vague)
  - 숨겨진 맹점/리스크 발견 (→ unknown)
  - 새로운 접근 방향 (→ metamedium)
```

### Phase 3: 추천 + 실행

진단 결과를 보여주고, 해당 스킬로 바로 이어간다:

```markdown
## 진단 결과

**상황**: [입력된 상황 요약]
**추천 스킬**: my-clarify-[vague/unknown/metamedium]
**이유**: [왜 이 스킬인지 1줄 설명]

---
[해당 스킬 프로토콜 실행]
```

---

## 빠른 판단 치트시트

```
"뭘 만들어야 할지 모르겠어"          → vague
"이 계획 맞는지 모르겠어"            → unknown
"열심히 하는데 효과가 없어"          → metamedium
"모호한 지시를 받았어"               → vague
"전략에 구멍이 있는 것 같아"         → unknown
"같은 방식이 더 이상 안 먹혀"        → metamedium
"어떻게 접근해야 할지 모르겠어"      → vague 먼저 진단
```

---

## 규칙

1. 상황을 먼저 파악하고 진단한다
2. AskUserQuestion으로 방향을 선택하게 한다
3. 진단 결과와 이유를 명확히 보여준다
4. 추천 스킬의 프로토콜을 바로 이어서 실행한다
5. 한 번에 하나의 스킬만 실행한다
