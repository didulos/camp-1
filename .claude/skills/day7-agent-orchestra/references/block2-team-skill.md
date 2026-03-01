# Block 2: 팀 스킬 제작 (my-team-X)

📖 공식 문서: https://docs.anthropic.com/en/docs/claude-code/teams

---

## EXPLAIN (Phase A — Turn 1)

### 팀 오케스트레이션이란?

서브에이전트는 한 번 쓰고 사라지는 임시 직원이라면,
팀 오케스트레이션은 **지속적으로 소통하며 협업하는 팀**을 만드는 것이다.

### 핵심 도구 3가지

| 도구 | 역할 | 실생활 비유 |
|------|------|-----------|
| `TeamCreate` | 팀 생성 | 팀을 공식적으로 조직 |
| `TaskCreate` + `TaskUpdate` | 업무 배분 + 진행 관리 | 업무 지시 + 진행 확인 |
| `SendMessage` | 에이전트 간 소통 | 팀 채팅 메시지 |

### 서브에이전트 vs 팀 에이전트 비교

| 구분 | 서브에이전트 | 팀 에이전트 |
|------|------------|-----------|
| 수명 | 작업 끝나면 소멸 | 여러 턴에 걸쳐 지속 |
| 소통 | 팀장에게만 보고 | SendMessage로 서로 소통 |
| 적합한 경우 | 단발성 병렬 작업 | 협업이 필요한 복잡한 프로젝트 |
| 예시 | "두 파일 동시에 분석해줘" | "3명이 역할 나눠서 보고서 써줘" |

### 팀 스킬의 전형적 구조

```
SKILL.md 실행 흐름:

1. TeamCreate → 팀 이름으로 팀 생성
2. TaskCreate × N → 각 역할에 업무 배분
3. Agent tool × N → 팀원 에이전트 스폰 (team_name 지정)
4. SendMessage → 팀장 ↔ 팀원 결과 교환
5. 최종 결과 수합 → 사용자에게 전달
```

### 팀 유형 예시

| 팀 이름 | 팀원 구성 | 용도 |
|---------|----------|------|
| `my-team-report` | 수집 + 정리 + 요약 | 주제별 보고서 자동 생성 |
| `my-team-research` | 탐색 + 분석 + 인사이트 | 심층 조사 자동화 |
| `my-team-content` | 수집 + 퀴즈 + 리포트 | 콘텐츠 학습 자동화 |

---

## EXECUTE

### Step 1: 팀 유형 선택

AskUserQuestion:

```
question: "어떤 에이전트 팀을 만들고 싶으세요?"
header: "팀 유형 선택"
options:
  - label: "my-team-report (보고서 팀)"
    description: "주제 입력 → 수집 + 정리 + 요약 에이전트가 협력해 보고서 생성"
  - label: "my-team-research (리서치 팀)"
    description: "주제 입력 → 탐색 + 분석 + 인사이트 에이전트가 협력해 조사 결과 생성"
  - label: "my-team-content (콘텐츠 학습 팀)"
    description: "URL 입력 → 수집 + 퀴즈 + 학습 리포트 에이전트가 협력"
  - label: "직접 정의하기"
    description: "팀 이름과 에이전트 역할을 직접 설명해주세요"
```

### Step 2: 스킬 파일 생성

선택된 팀 유형에 맞는 SKILL.md를 `.claude/skills/my-team-{선택}/SKILL.md`에 생성한다.

**my-team-report 예시 템플릿:**

```markdown
---
name: my-team-report
description: 주제를 입력하면 수집 에이전트 + 정리 에이전트 + 요약 에이전트가 협력해 보고서를 만든다. "보고서 팀", "팀 보고서", "my-team-report" 요청에 사용.
---

# 보고서 팀 (my-team-report)

주제를 입력하면 3명의 에이전트가 협력해 보고서를 만든다.

## 실행

1. AskUserQuestion으로 보고서 주제를 입력받는다
2. TeamCreate로 "report-team" 팀을 생성한다
3. TaskCreate로 3개의 업무를 생성한다:
   - Task A: 주제 관련 정보 수집 (웹 검색)
   - Task B: 수집된 내용 구조화 및 정리
   - Task C: 최종 보고서 초안 작성
4. Agent tool로 3개의 팀원 에이전트를 스폰한다 (team_name: "report-team")
5. 각 에이전트가 TaskUpdate로 완료를 보고한다
6. 팀장이 결과를 수합해 최종 보고서를 출력한다
```

파일 생성 후 확인:
```bash
cat .claude/skills/my-team-{선택}/SKILL.md
```

👆 위 내용을 직접 실행해보세요. 완료되면 알려주세요.

---

## QUIZ (Phase B — Turn 2)

참가자가 스킬 생성 완료를 알리면 2문제를 순서대로 출제한다.

**[Block 2 / Q1]**

```
question: "팀 에이전트와 서브에이전트의 가장 큰 차이는 무엇인가요?"
header: "Block 2 Q1"
multiSelect: false
options:
  - label: "팀 에이전트가 더 빠르다"
    description: "속도는 구조의 차이가 아니라 작업 분배 방식의 차이"
  - label: "팀 에이전트는 여러 턴에 걸쳐 소통하며 지속된다"
    description: "지속성 + SendMessage 소통이 팀 에이전트의 핵심 (정답)"
  - label: "서브에이전트는 인터넷을 쓸 수 없다"
    description: "인터넷 접근 가능 여부는 에이전트 유형과 무관"
  - label: "팀 에이전트는 더 많은 파일을 읽는다"
    description: "파일 읽기 한도는 에이전트 유형과 무관"
```

정답: B

**[Block 2 / Q2]**

```
question: "SendMessage 도구의 역할은 무엇인가요?"
header: "Block 2 Q2"
multiSelect: false
options:
  - label: "이메일을 보내는 도구"
    description: "이메일 발송은 다른 MCP 도구의 역할"
  - label: "Slack 메시지를 보내는 도구"
    description: "Slack 연동은 별도 MCP 설정 필요"
  - label: "에이전트끼리 메시지를 주고받는 도구"
    description: "팀장 ↔ 팀원, 팀원 ↔ 팀원 간 소통 (정답)"
  - label: "GitHub에 커밋 메시지를 남기는 도구"
    description: "git commit은 Bash 도구의 역할"
```

정답: C

2문제 완료 후: "my-team-X 스킬이 완성되었습니다! Block 3에서는 이 스킬을 실제 PRD와 연결해볼 거예요."
