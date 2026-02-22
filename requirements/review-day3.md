# Day 3: Clarify — 모호함을 명확함으로 — 개념 복습

> 작성일: 2026-02-22
> 원본: day3-clarify 교안 기반

---

## Block 0: 모호함의 3가지 유형

### 핵심 프레임

```
┌────────────────────────────────────────────────────────┐
│  유형 1: WHAT이 불명확  →  clarify:vague               │
│  "로그인 기능 추가해줘" — 어떤 방식? 어떤 조건?          │
│                                                        │
│  유형 2: 전략에 맹점    →  clarify:unknown              │
│  "계획은 있는데 뭔가 빠진 느낌" — 모르는지도 모른다       │
│                                                        │
│  유형 3: 방식이 틀렸다  →  clarify:metamedium           │
│  "열심히 하는데 효과가 없어" — 다르게 해야 한다           │
└────────────────────────────────────────────────────────┘
```

### 소방안전관리자 업무 비유

| 상황 | clarify 유형 |
|------|-------------|
| 상사가 "점검 보고서 좀 정리해줘" — 형식? 언제까지? 어느 시설? | **vague** |
| 새 건물 안전 계획 — "내가 뭘 놓치고 있는지조차 모른다" | **unknown** |
| 매달 같은 훈련인데 참여도 저하 — 훈련 방식 자체를 바꿔야 | **metamedium** |

---

## Block 1: clarify:vague — 모호한 요청 → 명확한 스펙

### 핵심 원리: Hypotheses as Options

```
BAD  (열린 질문): "어떤 로그인 방식을 원하세요?"
                  → 사용자가 모든 옵션을 직접 떠올려야 함 (인지 부하 높음)

GOOD (가설 제시): "OAuth(구글/깃헙) / 이메일+비밀번호 / 매직링크 중 어떤 건가요?"
                  → 고르기만 하면 됨 (인지 부하 낮음)
```

> 비유: "뭐 드시겠어요?"(BAD) vs 메뉴판을 내미는 것(GOOD)

### 진단 4가지 범주

| 범주 | 질문 |
|------|------|
| **Scope** | 전체 대상인가, 일부만인가? |
| **Behavior** | 성공/실패 시 어떻게 동작해야 하나? |
| **Constraints** | 시간, 성능, 비용, 형식 제약이 있나? |
| **Priority** | 반드시 해야 하나, 있으면 좋은 건가? |

### 프로토콜

| Phase | 내용 |
|-------|------|
| 1. 진단 | 위 4가지 범주에서 불명확한 부분 파악 |
| 2. 질문 | AskUserQuestion으로 가설 선택지 제시 (5~8개 질문 상한) |
| 3. 요약 | Before/After 형태로 명확해진 스펙 보여주기 |
| 4. 저장 | requirements/ 폴더에 파일로 저장 |

### Before/After 형식

```markdown
## 요구사항 명확화 요약

### Before (원래 요청)
"[원문 그대로]"

### After (명확해진 스펙)
- 목표: [구체적인 설명]
- 범위: [포함/제외]
- 제약: [제한사항]
- 완료 기준: [어떻게 확인?]
```

**퀴즈 정답**: Hypotheses as Options를 쓰는 이유 = **사용자의 인지 부하를 줄이기 위해**.
선택지를 제시하면 직접 생각해낼 필요 없이 고르기만 하면 됨.

---

## Block 2: clarify:unknown — 전략의 맹점 발견

### vague vs unknown 핵심 차이

```
clarify:vague   → WHAT이 불명확. 요청 자체가 모호함.
                  "로그인 기능 추가해줘" (어떤 방식?)

clarify:unknown → WHAT을 모르는지도 모름. 계획에 맹점이 있음.
                  "이 계획 괜찮아 보이는데... 뭘 놓치고 있을까?"
```

핵심: vague는 "요청이 불완전", unknown은 "계획이 완전해 보이지만 blind spot이 있다".

### Known/Unknown 4분면

```
              아는 것            모르는 것
           ┌─────────────┬─────────────────┐
아는지     │  KK          │ KU              │
안다       │ (이미 확실)  │ (알고 있는 모름) │  ← 질문으로 다룰 수 있음
           ├─────────────┼─────────────────┤
모르는지   │  UK          │ UU              │  ← 진짜 위험 지대
모른다     │ (숨은 자산)  │ (진짜 맹점)      │    (모르는지도 모름)
           └─────────────┴─────────────────┘
```

**목표**: UU(Unknown Unknowns)를 KU(Known Unknowns)로 만드는 것.
"모르는지도 몰랐던 것"을 "이걸 모르는구나"로 인식시키는 것.

### 3라운드 질문 패턴

| 라운드 | 목적 | 특징 |
|--------|------|------|
| R1 | 4분면 초안 검증 | 전체를 훑는 넓은 질문 (3~4개) |
| R2 | 약한 고리 집중 | R1 답변 보고 설계 (사전 준비 금지) |
| R3 | 실행 세부사항 | 선택사항 — 충분하면 생략 |

> 총 7~10개 질문 상한. R2는 반드시 R1 답변을 본 후 설계한다.

### 맹점 질문 4가지 영역

| 영역 | 질문 패턴 |
|------|----------|
| **가정(KK 검증)** | "이게 정말 확실한가?" |
| **약한 연결(KU)** | "가장 불확실한 전환점은?" |
| **숨은 자산(UK)** | "갖고 있는데 안 쓰는 것은?" |
| **진짜 맹점(UU)** | "가장 두려운 시나리오는?" |

**퀴즈 정답**: vague와 unknown의 차이 = **vague는 요청이 불완전, unknown은 계획에 맹점**.
길이나 난이도의 문제가 아니라 모호함의 유형이 다르다.

---

## Block 3: clarify:metamedium — 방식 자체를 바꿀 때

### Alan Kay의 Metamedium 개념

```
medium    = 형식, 방법, 도구
metamedium = 형식 자체를 다루는 능력
```

> "A change of perspective is worth 80 IQ points." — Alan Kay

```
일반 개선: 같은 방법으로 더 잘하기  →  content(내용) 최적화  →  선형 레버리지
metamedium: 방법 자체를 바꾸기     →  medium(형식) 전환     →  지수적 레버리지
```

### Diminishing Returns 3가지 신호

| 신호 | 의미 |
|------|------|
| 열심히 하는데 효과가 줄어든다 | 내용 개선의 한계 도달 |
| 같은 방식이 안 먹힌다 | 새로운 medium 필요 |
| "더 잘해야 해"가 아니라 "다르게 해야 해" | metamedium 전환 시점 |

**2개 이상 해당 → 형식 전환 신호**

### Content vs Form 분류

```
[CONTENT] 현재 보고서의 내용을 더 잘 쓰기   → 내용 최적화 (선형)
[FORM]    보고서 형식을 대시보드로 바꾸기    → 형식 전환 (지수적)
```

### 형식 대안 제시 패턴

| 현재 medium | 대안 1 | 대안 2 | 대안 3 |
|------------|--------|--------|--------|
| 매월 보고서 | 대시보드 | 영상 요약 | 1페이지 요약 |
| 반복 훈련 | 실전 시뮬레이션 | 동료 교육 | 게임화 |
| 인풋 위주 공부 | 아웃풋 기반 학습 | 가르치기 | 컨텍스트 누적 |

**퀴즈 정답**: 같은 형식 보고서를 6개월 후 아무도 안 읽음 = **diminishing returns → metamedium**.
내용이 아무리 좋아도 형식이 반복되면 주목도가 떨어진다.

---

## Block 4: my-clarify — 통합 라우터 스킬

### 판단 로직

```
상황 입력
    ↓
Q1: WHAT이 불명확한가?          YES → my-clarify-vague
    NO ↓
Q2: 계획에 맹점이 있는가?        YES → my-clarify-unknown
    NO ↓
Q3: 같은 방법 효과가 줄었는가?   YES → my-clarify-metamedium
    NO → 다시 상황 설명 요청
```

### 빠른 판단 치트시트

```
"뭘 만들어야 할지 모르겠어"          → /my-clarify-vague
"계획에 구멍이 있는 것 같아"          → /my-clarify-unknown
"열심히 해도 효과가 없어"            → /my-clarify-metamedium
"잘 모르겠어"                       → /my-clarify (자동 진단)
```

### Day 3에서 만든 스킬 4종

| 스킬 | 파일 위치 | 역할 |
|------|----------|------|
| `my-clarify-vague` | `.claude/skills/my-clarify-vague/SKILL.md` | WHAT 명확화 |
| `my-clarify-unknown` | `.claude/skills/my-clarify-unknown/SKILL.md` | 맹점 발견 |
| `my-clarify-metamedium` | `.claude/skills/my-clarify-metamedium/SKILL.md` | 형식 전환 |
| `my-clarify` | `.claude/skills/my-clarify/SKILL.md` | 통합 라우터 |

---

## Day 3 핵심 인사이트

### 1. 모호함에는 종류가 있다

같은 "막막함"이라도:
- WHAT이 없으면 → vague
- 맹점이 두려우면 → unknown
- 방식 자체가 문제면 → metamedium

### 2. 이 캠프 구조 자체가 metamedium이다

```
기존 학습: 배운다 → 기억 시도 → 망각
이 캠프:  배운다 → 즉시 파일/스킬로 출력 → requirements/에 저장 → 영구 보존
```

"읽은 것"이 아니라 "만든 것"이기 때문에 기억에 남는다.

### 3. 오늘 실제로 저장한 분석 결과들

| 파일 | 적용 스킬 |
|------|----------|
| `requirements/fire-safety-automation.md` | my-clarify-vague |
| `requirements/ai-business-blind-spots.md` | my-clarify-unknown |
| `requirements/ai-learning-metamedium.md` | my-clarify-metamedium |
| `requirements/ai-business-study-order.md` | my-clarify |

---

## 3일 연결 구조

```
Day 1: Claude Code 환경 + 7가지 기능 이해
    └─ CLAUDE.md / Skill / MCP / Subagent / Teams / Hook / Plugin

Day 2: Context Sync 스킬 직접 제작
    └─ Skill + MCP + Subagent를 하나의 실전 도구로 조립

Day 3: 모호함 해결 도구 4종 제작
    └─ my-clarify-vague + unknown + metamedium + 통합 my-clarify
```
