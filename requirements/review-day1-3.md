# AI Native Camp Day 1~3 개념 복습

> 작성일: 2026-02-22
> 대상: 소방안전관리자 → AI 비즈니스 전환 준비 중

---

## Day 1: Claude Code 핵심 7가지

Claude Code는 터미널에서 실행하는 AI 코딩 어시스턴트다.
단순 채팅이 아니라 **파일을 읽고, 쓰고, 실행하는** 에이전트다.

### 7가지 핵심 기능

| 기능 | 역할 | 핵심 개념 |
|------|------|-----------|
| **CLAUDE.md** | 프로젝트 지침서 | Claude가 대화 시작마다 자동으로 읽는 파일. 프로젝트 규칙, 구조, 주의사항을 여기에 적는다 |
| **Skills** | 반복 작업 자동화 | `/skill-name` 으로 호출. `.claude/skills/` 폴더 안에 SKILL.md로 만든다 |
| **MCP** | 외부 도구 연결 | Model Context Protocol. Notion, Gmail, GitHub 등을 Claude에 연결하는 표준 방식 |
| **Sub-agents** | 하위 작업 위임 | 복잡한 작업을 하위 에이전트에게 분리해서 맡김. 병렬 처리 가능 |
| **Agent Teams** | 팀 단위 협업 | 여러 에이전트가 TaskList를 공유하며 협력. 리더 에이전트가 조율 |
| **Hooks** | 이벤트 자동 실행 | 파일 저장, 커밋 등 특정 이벤트에 자동으로 실행되는 명령어 |
| **Plugins** | 공유 스킬 설치 | `npx skills add`로 다른 사람이 만든 스킬을 설치해서 쓸 수 있음 |

### 핵심 인사이트

> Claude Code의 힘은 단순 질문/답변이 아니라,
> **구조화된 명령(SKILL.md)** 으로 반복 작업을 자동화하는 데 있다.

```
일반 ChatGPT 사용:  질문 → 답변 → 복사  (매번 반복)
Claude Code 사용:  /my-skill → 자동 실행  (한 번 만들면 영구 사용)
```

---

## Day 2: Context Sync + MCP

### Context Sync

**"매일 아침 흩어진 정보를 한 곳에 모으는 자동화"**

```
Gmail + Calendar + Notion + GitHub
         ↓ (MCP로 연결)
    Claude Code 수집
         ↓
  하나의 sync 문서 생성
```

| 항목 | 내용 |
|------|------|
| **목적** | 여러 외부 도구의 오늘 정보를 하나의 문서로 통합 |
| **방식** | MCP 서버로 각 도구에 연결 → 병렬 수집 → 마크다운 출력 |
| **결과** | `/my-context-sync` 스킬 하나로 매일 아침 컨텍스트 정리 |

### MCP (Model Context Protocol)

Anthropic이 만든 **외부 도구 연결 표준**. 플러그 꽂듯이 도구를 연결한다.

```
Claude Code  ←→  MCP 서버  ←→  Notion
                            ←→  Gmail
                            ←→  GitHub
                            ←→  Slack
```

**연결 방법:**
```bash
claude mcp add notion-mcp -s user -- npx -y notion-mcp-server
```

**핵심 인사이트:**
> MCP 없이는 Claude가 외부 세계를 볼 수 없다.
> MCP가 있으면 Claude가 내 Notion 페이지, 이메일, 캘린더를 직접 읽고 쓴다.

---

## Day 3: Clarify — 모호함을 해체하는 3가지 도구

### 핵심 프레임: 모호함에는 3가지 종류가 있다

```
┌────────────────────────────────────────────────────────┐
│  유형 1: WHAT이 불명확  →  clarify:vague               │
│  "로그인 기능 추가해줘" — 어떤 방식? 어떤 조건?          │
│                                                        │
│  유형 2: 맹점이 있다    →  clarify:unknown              │
│  "계획은 있는데 뭔가 빠진 느낌" — 모르는지도 모른다       │
│                                                        │
│  유형 3: 방식이 틀렸다  →  clarify:metamedium           │
│  "열심히 하는데 효과가 없어" — 다르게 해야 한다           │
└────────────────────────────────────────────────────────┘
```

---

### clarify:vague — 모호한 요청 → 명확한 스펙

**핵심 원리: Hypotheses as Options**

```
BAD  (열린 질문): "어떤 걸 원하세요?"
                  → 상대방이 모든 가능성을 떠올려야 함

GOOD (가설 제시): "A / B / C 중 어떤 건가요?"
                  → 고르기만 하면 됨
```

**프로토콜:**

| Phase | 내용 |
|-------|------|
| 1. 진단 | Scope / Behavior / Constraints / Priority 중 뭐가 불명확? |
| 2. 질문 | AskUserQuestion으로 가설 선택지 제시 (5~8개 질문 상한) |
| 3. 요약 | Before/After 형태로 명확해진 스펙 보여주기 |
| 4. 저장 | requirements/ 폴더에 파일로 저장 |

**오늘 실습:** 소방 점검 보고서 자동화 → `requirements/fire-safety-automation.md`

---

### clarify:unknown — 전략의 맹점 발견

**핵심 프레임: Known/Unknown 4분면**

```
              아는 것           모르는 것
           ┌──────────────┬─────────────────┐
아는지     │  KK          │ KU              │
안다       │  (이미 확실)  │ (알고 있는 불확실)│ ← 질문으로 다룰 수 있음
           ├──────────────┼─────────────────┤
모르는지   │  UK          │ UU              │ ← 진짜 위험 지대
모른다     │  (숨은 자산) │ (진짜 맹점)      │   (모르는지도 모름)
           └──────────────┴─────────────────┘
```

**목표**: UU(Unknown Unknowns)를 발견하는 것
**방법**: R1(전체 훑기) → R2(약한 고리 집중) → 플레이북 출력

**오늘 실습 핵심 발견:**
- AI 커뮤니티에서 첫 고객을 찾으려는 계획이 UU였다
- 실제 강점(소방 전문성)을 소방 커뮤니티에서 활용하는 경로가 숨어 있었다

**오늘 실습:** `requirements/ai-business-blind-spots.md`, `requirements/ai-business-study-order.md`

---

### clarify:metamedium — 방식 자체를 바꿀 때

**핵심 개념: Alan Kay의 Metamedium**

```
medium    = 형식, 방법, 도구
metamedium = 형식 자체를 다루는 능력
```

> "A change of perspective is worth 80 IQ points." — Alan Kay

| 구분 | 설명 | 레버리지 |
|------|------|---------|
| **Content 최적화** | 같은 방법으로 더 잘하기 | 선형 — 노력에 비례 |
| **Form 전환** | 방법 자체를 바꾸기 | 지수적 — 새 형식이 무한한 내용을 만든다 |

**Diminishing Returns 신호 (2개 이상 해당 시 전환 필요):**
1. 현재 방식을 오래 써왔다
2. 같은 노력 대비 효과가 줄고 있다
3. "더 잘하기"로 해결되지 않는 느낌

**오늘 핵심 발견:**
> 이 캠프의 구조 자체가 Form 전환이다.
> "읽고 기억" → "만들고 저장" — 배운 것이 파일로 존재하니 기억에 의존하지 않는다.

**오늘 실습:** `requirements/ai-learning-metamedium.md`

---

### my-clarify — 통합 라우터

3종 스킬을 자동으로 진단하고 연결하는 통합 스킬.

```
상황 입력
    ↓
Q1: WHAT이 불명확한가?  → YES → my-clarify-vague
    NO  ↓
Q2: 계획에 맹점이 있나?  → YES → my-clarify-unknown
    NO  ↓
Q3: 방식 효과가 줄나?   → YES → my-clarify-metamedium
```

---

## 3일 전체 연결 구조

```
Day 1: Claude Code 환경 구축
  └─ CLAUDE.md + Skills + MCP + Hooks + Plugins

Day 2: 외부 도구 연결 + 첫 스킬 제작
  └─ MCP로 Notion/Gmail 연결 → my-context-sync 스킬 완성

Day 3: 모호함 해결 도구 4종 제작
  └─ my-clarify-vague → my-clarify-unknown → my-clarify-metamedium → my-clarify (통합)

공통 패턴:
  배운다 → 즉시 파일/스킬로 출력 → requirements/에 저장 → 영구 보존
```

---

## 빠른 참조 치트시트

```
"뭘 만들어야 할지 모르겠어"          → /my-clarify-vague
"계획에 구멍이 있는 것 같아"          → /my-clarify-unknown
"열심히 해도 효과가 없어"            → /my-clarify-metamedium
"잘 모르겠어"                       → /my-clarify (자동 진단)

외부 도구 연결하고 싶어              → MCP 추가
매일 반복 작업 자동화하고 싶어       → 스킬 만들기 (SKILL.md)
프로젝트 규칙을 Claude에게 알리고 싶어 → CLAUDE.md 작성
```
