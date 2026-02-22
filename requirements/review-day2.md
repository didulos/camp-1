# Day 2: Context Sync 스킬 만들기 — 개념 복습

> 작성일: 2026-02-22
> 원본: day2-create-context-sync-skill 교안 기반

---

## Block 0: Context Sync란?

### 핵심 아이디어

매일 아침 여러 앱을 열어 정보를 확인하는 "컨텍스트 스위칭"을 자동화하는 것.

```
평소 (30분)                     Context Sync 이후 (1분)
────────────                    ──────────────────────
Slack 열기                       "싱크해줘" (한 마디)
Gmail 열기                              │
Calendar 열기         ──▶         Claude가 알아서 수집
Notion 열기                             │
= 30분 소요                        하나의 문서로 정리!
```

### Day 1과의 연결

> Day 1 Block 3-2에서 **스킬(Skill)** = 반복 업무 레시피를 배웠다.
> Day 2에서는 그 스킬을 **직접 만든다** — 여러 도구를 연결하는 실전 스킬로.

### 연결할 수 있는 도구

| 도구 | 모아올 정보 |
|------|------------|
| Slack | 채널 메시지, 멘션, 공지 |
| Gmail | 안 읽은 메일, 회신 필요한 메일 |
| Google Calendar | 오늘/이번 주 일정 |
| Notion | 진행 중 태스크, 기한 임박 항목 |
| GitHub | 커밋 내역, PR 상태 |

> 도구 선택 기준: "매일 아침 가장 먼저 여는 앱"이 첫 번째 연결 대상.

**퀴즈 정답**: Context Sync = **여러 도구에서 정보를 모아 하나의 문서로 정리**하는 스킬.

---

## Block 1: Explore 에이전트 — 읽기 전용 subagent

### Day 1 복습 → 실전 적용

Day 1 Block 3-4에서 **Subagent** = 독립된 공간에서 특정 작업 전담 처리를 배웠다.
Day 2 Block 1에서는 그 subagent 중 **Explore 에이전트**를 사용한다.

### Explore 에이전트란?

| 구분 | 일반 Subagent | Explore 에이전트 |
|------|--------------|-----------------|
| 역할 | 다양한 작업 수행 | 파일/폴더 탐색 **전문** |
| 권한 | 읽기 + 쓰기 | **읽기 전용** (안전) |
| 용도 | 분석, 작성, 실행 | 프로젝트 구조 파악 |

```
Claude ── "이 프로젝트 구조 파악해줘"
  │
  ▼ subagent_type: Explore
┌─ Explore 에이전트 ──────────────┐
│ 읽기 전용으로 폴더/파일 탐색     │
│                                │
│  📁 .claude/skills/            │
│  📄 .mcp.json (MCP 설정)       │
│  📄 .env (환경변수)             │
└────────────────────────────────┘
  │
  ▼ 결과 전달
Claude ── "이런 구조입니다. 스킬을 수정하겠습니다"
```

### 왜 탐색하는가?

> 요리 시작 전 냉장고를 여는 것과 같다.
> `.mcp.json`에 이미 설정된 MCP, `.env`의 API 키를 파악해서 스킬을 프로젝트에 맞게 조정한다.

**퀴즈 정답**:
- Explore 에이전트 = **읽기 전용** 파일/폴더 탐색 전문 subagent
- 탐색 이유 = **기존 설정 파악 후 스킬을 환경에 맞게 조정**하기 위해

---

## Block 2: 도구 연결 3가지 방법

### 연결 방법 우선순위

```
1순위: claude.ai Connectors (클릭 몇 번)
──────────────────────────────────────────
  https://claude.ai/settings/connectors 에서 로그인만 하면 자동 연결
  API 키 불필요. 설정 파일 불필요.
  → 비유: 블루투스 자동 연결

2순위: claude mcp add 명령어 (터미널 한 줄)
──────────────────────────────────────────
  claude mcp add --transport http slack https://api.slack.com/mcp
  → .mcp.json 파일을 Claude가 자동으로 만들어줌
  → 비유: 와이파이 비밀번호 한 번 입력

3순위: API 스크립트 (Claude가 코드 작성)
──────────────────────────────────────────
  MCP 서버가 없는 도구 (Gmail, Calendar 등)
  → Claude가 Python 스크립트를 직접 작성
  → 사용자는 보기만 하면 됨
  → 비유: 맞춤형 케이블 제작
```

| | Connectors | mcp add | API 스크립트 |
|--|-----------|---------|-------------|
| 난이도 | 가장 쉬움 | 쉬움 | Claude가 대신 |
| 대표 도구 | Slack, Notion, GitHub | HTTP MCP 있는 도구 | Gmail, Calendar |
| API 키 필요 | ❌ | 경우에 따라 | ✅ |

### 막혔을 때 Plan B

```
Fetch MCP만으로 시작하기:
  claude mcp add fetch -- npx -y @anthropic-ai/mcp-fetch@latest

  → RSS 피드, 공개 API, 웹페이지 수집 가능
  → 인증 없이 바로 사용 가능
  → 완벽한 연결보다 동작하는 스킬이 더 중요하다
```

**퀴즈 정답**:
- 가장 쉬운 방법 = **claude.ai Connectors** (로그인만, API 키 불필요)
- MCP 없는 도구 = **Claude가 API 스크립트 직접 작성** (사용자는 보기만)

---

## Block 3: 병렬 수집 — Subagent 실전 적용

### "병렬 수집"이란?

```
❌ 순차 수집 (90초):
  Slack(30초) → Gmail(30초) → Calendar(30초)

✅ 병렬 수집 (30초):
  Slack(30초)    ─┐
  Gmail(30초)     ├── 동시에!
  Calendar(30초) ─┘
```

### 카페 비유

| 방식 | 비유 | 시간 |
|------|------|------|
| 순차 수집 | 직원 1명이 주문→커피→디저트→서빙 | 30분 |
| 병렬 수집 | 직원 3명이 각자 역할 분담 | 10분 |

### 구조

```
┌─ 메인 Claude ─────────────────────────────────────┐
│  "싱크해줘" 요청 받음                               │
│                                                   │
│  ┌─ Subagent 1 ─┐  ┌─ Subagent 2 ─┐  ┌─ Subagent 3 ─┐
│  │ Slack 수집    │  │ Gmail 수집    │  │ Calendar 수집  │
│  └──────┬───────┘  └──────┬───────┘  └──────┬────────┘
│         └──────────────── 동시 실행 ──────────┘
│                           ▼
│               결과 모아서 통합 문서 작성
└───────────────────────────────────────────────────┘
```

### 수집 실패 시 대응

| 원인 | 해결 방법 |
|------|----------|
| 인증/API 키 문제 (가장 흔함) | 키 재발급 또는 재입력 |
| 네트워크 문제 | 잠시 후 재시도 |
| 권한 문제 | 권한 요청 또는 대상 변경 |
| MCP 설정 문제 | `/mcp` 명령으로 상태 확인 |

**퀴즈 정답**:
- 병렬 수집 장점 = **여러 소스를 동시에 수집해서 시간 절약**
- 실패 시 = **실패 원인 리포트 + 재시도** (다른 소스는 영향 없음)

---

## Block 4: Output Format — 수집 결과 어디에 내보낼 것인가?

### 3가지 출력 옵션

```
수집된 정보
  ├── Markdown 파일 (기본, 항상 포함)   sync/YYYY-MM-DD-context-sync.md
  ├── Slack 채널 전송 (선택)           → Slack MCP 연결 필요
  └── Notion 페이지 생성 (선택)        → Notion MCP 연결 필요
```

| 옵션 | 장점 | 필요 조건 |
|------|------|----------|
| Markdown 파일 | 가장 간단, 외부 연결 불필요 | 없음 |
| Slack 전송 | 팀원과 즉시 공유 | Slack MCP |
| Notion 페이지 | 날짜별 자동 축적 | Notion MCP |

**퀴즈 정답**:
- 가장 간단한 출력 = **Markdown 파일** (외부 서비스 연결 불필요)
- Slack 전송 조건 = **Slack MCP 연결** (Block 2에서 배운 것이 여기서 활용됨)

---

## Day 2 전체 흐름 요약

```
Block 0: Context Sync 개념 이해 + 연결할 도구 선택
    ↓
Block 1: Explore 에이전트로 프로젝트 현재 상태 파악
    ↓
Block 2: 도구 연결 (Connectors → mcp add → API 스크립트 순)
    ↓
Block 3: Subagent 병렬 수집 실행 + 결과 검증
    ↓
Block 4: 출력 형식 선택 (Markdown / Slack / Notion)
    ↓
Block 5: 최종 스킬 실행 → "싱크해줘" 한 마디로 완성
```

### Day 1 → Day 2 연결 구조

| Day 1 개념 | Day 2 적용 |
|-----------|-----------|
| Skill (Block 3-2) | my-context-sync 스킬 직접 제작 |
| MCP (Block 3-3) | Connectors / mcp add로 실제 도구 연결 |
| Subagent (Block 3-4) | 병렬 수집에 실전 적용 |

---

## 핵심 한 마디

> "싱크해줘" 한 마디 = Slack + Gmail + Calendar + Notion에서 동시 수집 → 하나의 문서로 정리.
> 이것이 Day 1에서 배운 Skill + MCP + Subagent가 합쳐진 결과다.
