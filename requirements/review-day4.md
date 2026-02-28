# Day 4: Wrap & Analyze — Multi-agent + session-wrap — 개념 복습

> 작성일: 2026-02-26
> 원본: day4-wrap-and-analyze 교안 기반

---

## Block 0: Multi-agent + 2-Phase Pipeline + session-wrap 개념

### 핵심 프레임

```
┌────────────────────────────────────────────────────┐
│  혼자 → 팀으로  :  하나의 Claude 대신 여러 전문 에이전트  │
│                                                    │
│  Phase 1 (병렬):  4명이 동시에 다른 분야 분석           │
│  Phase 2 (순차):  1명이 중복을 걸러내서 정리             │
└────────────────────────────────────────────────────┘
```

### 비유: 퇴근 전 팀장 보고 회의

| 팀장 역할 | 에이전트 | 하는 일 |
|----------|---------|---------|
| 문서담당 | doc-updater | 업데이트 필요한 문서 찾기 |
| 자동화담당 | automation-scout | 반복 패턴 발견 → 자동화 제안 |
| 학습담당 | learning-extractor | 오늘 배운 것 정리 |
| 후속작업담당 | followup-suggester | 다음에 할 일 제안 |
| **검수팀장** | **duplicate-checker** | **4명 결과에서 중복 제거** |

### 2-Phase Pipeline 전체 흐름

```
1. 변경 내용 확인 (오늘 뭘 했나?)
         ↓
2. Phase 1: 4개 에이전트 동시 분석 (병렬)
         ↓
3. Phase 2: duplicate-checker 중복 검증 (순차)
         ↓
4. 결과 통합 + 사용자 선택 (AskUserQuestion)
         ↓
5. 선택한 작업만 실행
```

> **병렬 vs 순차**: Phase 1이 병렬인 이유 — 4개 에이전트가 서로 의존하지 않기 때문.
> 각자 독립적으로 분석하므로 기다릴 필요 없이 동시에 실행.

**퀴즈 정답**: Phase 2가 필요한 이유 = 4명의 전문가가 **비슷한 제안을 겹쳐서 할 수 있기 때문**. 중복을 걸러내야 깔끔한 결과가 나온다.

---

## Block 1: session-wrap SKILL.md 직접 만들기

### SKILL.md = 스킬의 전부

```
my-session-wrap/
└── SKILL.md    ← 이 파일 하나가 스킬의 전부
```

### 6단계 레시피 비유

| 단계 | 레시피 비유 | SKILL.md에서 하는 일 |
|------|-----------|-------------------|
| Step 1 | 요리 제목 + 소개 | frontmatter (이름표) |
| Step 2 | 완성 사진 | Execution Flow 다이어그램 |
| Step 3 | 재료 준비 | 변경 내용 확인 (git status) |
| **Step 4** | **4가지 반찬 동시 조리** | **병렬 에이전트 4개** ← 핵심 |
| Step 5 | 맛 검수 | duplicate-checker 검증 |
| Step 6 | 상차리기 | 결과 통합 + AskUserQuestion |

### frontmatter 형식

```yaml
---
name: my-session-wrap
description: 세션 종료 시 작업 정리, 문서 업데이트, 학습 기록을 하는 스킬.
             "/wrap", "세션 정리", "마무리" 요청에 사용.
---
```

> **frontmatter** = 파일 맨 위 `---`로 감싸는 이름표.
> `name`은 호출 이름(`/my-session-wrap`), `description`은 자동 매칭 기준.

**퀴즈 정답**: Phase 1 에이전트가 병렬 실행되는 이유 = **서로 의존하지 않아서 동시에 실행 가능**.
doc-updater는 문서만, automation-scout은 패턴만 — 각자 다른 관점이라 기다릴 필요 없다.

---

## Block 2: 만든 스킬 실행 + 검증

### 실행 전 3가지 확인

| 확인 항목 | 이유 |
|----------|------|
| 파일 존재 여부 (`.claude/skills/my-session-wrap/SKILL.md`) | 파일 없으면 Claude가 스킬 인식 못 함 |
| frontmatter (name, description) | 스킬 인식의 기본 조건 |
| Claude 인식 확인 ("어떤 스킬이 설치되어 있어?") | 목록에 없으면 동작 안 함 |

### 스킬 실행 2가지 방법

```bash
# 방법 1: 슬래시 명령어 (직접 호출)
/my-session-wrap

# 방법 2: 자연어 (description 기반 자동 매칭)
세션 정리해줘
```

### 정상 동작 체크리스트

- [ ] 에이전트 4개 병렬 실행 표시
- [ ] Phase 2 검증 단계 실행
- [ ] AskUserQuestion 선택지 제시

### 문제 발생 시

| 증상 | 원인 | 해결 |
|------|------|------|
| 에이전트 2개만 실행 | Task 호출 2개 누락 | SKILL.md에 Task 4개 모두 있는지 확인 |
| 병렬 → 순차로 실행 | Task 호출이 별도 메시지에 나뉨 | 4개 Task 호출을 한 메시지에 묶기 |
| 선택지 안 나옴 | AskUserQuestion 누락 | Step 6 섹션 확인 |

**퀴즈 정답**: 스킬이 동작하지 않을 때 가장 먼저 확인할 것 = **SKILL.md의 frontmatter (name, description)**.
기본이 맞아야 나머지가 동작한다.

---

## Block 3: history-insight — 과거 세션 기록 분석

### 개념: 일기장 분석기

```
세션 기록 저장 위치: ~/.claude/projects/
                     (대화할 때마다 자동 저장)

세션 파일 구성:
  실제 대화     ≈  6%   ← history-insight가 추출하는 부분
  부속 자료     ≈ 94%   (파일 변경 이력 등)
```

> **비유**: 두꺼운 일기장에서 실제 글만 골라 읽고 패턴을 찾아주는 것.
> 부속 자료(영수증, 날씨 기록)는 걸러내고 진짜 내용만 분석.

### 활용 사례

| 질문 | history-insight가 하는 것 |
|------|--------------------------|
| "이번 주 가장 많이 한 작업은?" | 세션별 작업 분류 + 빈도순 정리 |
| "내 반복 실수 패턴이 있을까?" | 재시도·오류 패턴 추출 |
| "프로젝트별 작업 정리해줘" | 폴더별 세션 분류 + 요약 |

**퀴즈 정답**: 세션 파일에서 실제 대화 비중 = **약 6%**. 나머지 94%는 부속 자료.

---

## Block 4: session-analyzer — 스킬 실행 검증

### 개념: 설계도 vs 현장 대조 감독관

```
SKILL.md (설계도)
    +
실제 실행 기록 (CCTV 녹화본)
    ↓
session-analyzer 6단계 분석
    ↓
Expected vs Actual 비교 테이블 + PASS/FAIL 판정
```

### 6단계 분석

| 단계 | 하는 일 | 비유 |
|------|---------|------|
| 1 | 세션 파일 찾기 | CCTV 녹화본 찾기 |
| 2 | SKILL.md 파싱 | 설계도 읽기 |
| 3 | 세션 기록 분석 | 녹화본 재생 |
| 4 | 아티팩트 검증 | 결과물 현장 확인 |
| 5 | Expected vs Actual 비교 | 대조표 작성 |
| 6 | 리포트 생성 | PASS/FAIL 판정 |

### 비교 테이블 예시

| 구성요소 | 기대한 것 | 실제 결과 | 판정 |
|---------|-----------|-----------|------|
| doc-updater | 병렬 실행 | 병렬 실행 확인 | ✅ PASS |
| duplicate-chk | Phase 1 후 실행 | Phase 1 후 실행 | ✅ PASS |
| 요약 포맷 | Markdown 표 | 일반 텍스트 | ❌ FAIL |

**퀴즈 정답**: Day 4 가장 중요한 원칙 = **만들기 → 실행 → 검증의 반복 (iteration)**.
한 번에 완벽한 스킬은 없다. 반복하면서 개선하는 것이 핵심.

---

## Day 4 핵심 인사이트

### 1. Multi-agent = 혼자 하지 않기

```
기존: Claude 한 명이 순서대로 모든 분석
Day 4: 전문가 4명이 동시에 다른 각도로 분석
            → 시간 절약 + 더 풍부한 결과
```

### 2. SKILL.md 한 파일이 자동화 워크플로우

```
.claude/skills/my-session-wrap/SKILL.md
    ↓
/my-session-wrap 또는 "세션 정리해줘"
    ↓
4개 에이전트 병렬 분석 → 중복 검증 → 사용자 선택 → 실행
```

### 3. 검증 루프가 품질을 만든다

```
만들기 (Block 1)
    ↓
실행 (Block 2)
    ↓
검증 (Block 4: session-analyzer)
    ↓
수정 → 다시 실행 → 다시 검증...
```

### Day 1~4 연결 구조

```
Day 1: Claude Code 환경 + 7가지 기능 이해
    └─ CLAUDE.md / Skill / MCP / Subagent / Teams / Hook / Plugin

Day 2: Context Sync 스킬 직접 제작
    └─ Skill + MCP + Subagent를 하나의 실전 도구로 조립

Day 3: 모호함 해결 도구 4종 제작
    └─ my-clarify-vague + unknown + metamedium + 통합 my-clarify

Day 4: 세션 정리 자동화 스킬 제작
    └─ Multi-agent(병렬) + 2-Phase Pipeline + 검증 루프
```

---

## 주요 명령어 치트시트

```bash
# 세션 정리 (직접 호출)
/my-session-wrap

# 자연어로도 동일하게 동작
세션 정리해줘  /  마무리해줘  /  /wrap

# 과거 세션 분석
/history-insight

# 스킬 실행 검증
/session-analyzer
```
 ## 실전 메모 (2026-02-26 직접 사용 후 추가)
  - SKILL.md에 커밋 명세 섹션이 없으면 "커밋 생성" 선택 후 실행 방식이 매번 달라짐
  - .agents/skills/는 .claude/skills/의 배포 스냅샷 — 수정 시 두 곳 동기화 필요
  - CLAUDE.md가 .gitignore에 있어 커밋 대상 아님 (로컬 전용 파일)
  