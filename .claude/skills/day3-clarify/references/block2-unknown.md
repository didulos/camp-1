> 공식 문서: https://code.claude.com/docs/ko/skills

## EXPLAIN

Block 1에서 "요청이 모호할 때" 쓰는 clarify:vague를 배웠습니다. 이번엔 한 단계 더 어려운 상황 — "계획은 있는데 뭔가 빠진 것 같을 때" 쓰는 **clarify:unknown**입니다.

### clarify:vague vs clarify:unknown 차이

```
clarify:vague   → WHAT이 불명확. 요청이 모호함.
                  "로그인 기능 추가해줘" (어떤 방식?)

clarify:unknown → WHAT을 모르는지도 모름. 계획에 맹점이 있음.
                  "이 계획 괜찮아 보이는데... 뭘 놓치고 있을까?"
```

**핵심 차이**: vague는 "요청이 불완전"하고, unknown은 "계획이 완전해 보이지만 실은 blind spot이 있다"입니다.

### Known/Unknown 4분면

clarify:unknown은 이 프레임워크를 활용합니다:

```
              아는 것        모르는 것
           ┌─────────────┬─────────────┐
아는지 안다│ Known Knowns │Known Unknowns│  ← 이건 질문할 수 있음
           ├─────────────┼─────────────┤
모르는지   │Unknown Knowns│   Unknown   │  ← 이게 진짜 위험
모른다     │(직관, 경험)  │   Unknowns  │     (모르는지도 모름)
           └─────────────┴─────────────┘
```

**clarify:unknown의 목표**: Unknown Unknowns를 Unknown Knowns로 만드는 것. "모르는지도 몰랐던 것"을 "이걸 모르는구나"로 인식시키는 것.

### SKILL.md를 3단계로 만든다

| 단계 | 내용 | 하는 일 |
|------|------|---------|
| Step 1 | frontmatter | 스킬 이름, 설명, 트리거 키워드 |
| Step 2 | 4분면 분석 방법 | 어떤 질문으로 맹점을 찾는지 |
| Step 3 | 가설 질문 패턴 | Unknown Unknowns를 드러내는 질문 유형 |

---

## EXECUTE

> **Fast Track**: "clarify:unknown 원본 스킬을 참고해서 .claude/skills/my-clarify-unknown/SKILL.md를 만들어줘. Known/Unknown 4분면 + 가설 기반 맹점 질문 + 분석 요약 포함해서."

### 준비: clarify:unknown 원본 체험

```
/clarify:unknown

전략: "우리 팀이 Claude Code를 도입해서 업무 효율을 높이려고 합니다.
MCP로 Notion과 연결하고, 매일 아침 context sync를 실행할 계획입니다."
```

어떤 맹점 질문들이 나오는지 주목하세요. "이미 생각한 것"이 아니라 "생각하지 못한 것"을 드러내는 질문인지 확인하세요.

### Step 1: 파일 생성 + frontmatter

```
.claude/skills/my-clarify-unknown/SKILL.md를 만들고 frontmatter를 추가해줘:
- name: my-clarify-unknown
- description: 전략이나 계획의 숨겨진 맹점을 Known/Unknown 4분면으로 분석하는 스킬. "뭘 놓치고 있지", "전략 점검", "blind spot", "가정 점검" 요청에 사용.
```

### Step 2: 4분면 분석 섹션 추가

```
SKILL.md에 4분면 분석 방법 섹션을 추가해줘.
Known Unknowns(이미 알고 있는 모르는 것)와 Unknown Unknowns(모르는지도 모르는 것)을 구분하고,
Unknown Unknowns를 드러내는 데 집중한다고 명시해줘.
```

### Step 3: 맹점 질문 패턴 추가

```
SKILL.md에 맹점을 드러내는 질문 패턴을 추가해줘.
4가지 영역에서 가설 질문:
1. 가정(Assumptions): 당연하다고 여기는 것 중 틀릴 수 있는 것
2. 의존성(Dependencies): 이 계획이 전제하는 외부 조건
3. 리스크(Risks): 잘못될 수 있는 시나리오
4. 측정(Metrics): 성공을 어떻게 확인할 것인지
```

### 최종 확인

```
만들어진 my-clarify-unknown/SKILL.md 전체를 보여줘.
```

---

## QUIZ

```json
AskUserQuestion({
  "questions": [{
    "question": "clarify:vague와 clarify:unknown의 핵심 차이는?",
    "header": "Quiz 2",
    "options": [
      {"label": "vague는 요청이 불완전, unknown은 계획에 맹점", "description": "vague=WHAT 불명확, unknown=모르는지도 모름"},
      {"label": "vague는 짧은 요청, unknown은 긴 계획서에 사용", "description": "길이에 따라 구분"},
      {"label": "vague는 초보자용, unknown은 전문가용", "description": "난이도에 따라 구분"}
    ],
    "multiSelect": false
  }]
})
```

**정답: 1번.** vague는 요청 자체가 불완전해서 WHAT을 채워야 한다. unknown은 계획이 완전해 보이지만 실은 "모르는지도 모르는" 맹점(Unknown Unknowns)이 숨어 있다. 길이나 난이도의 문제가 아니라, 모호함의 **유형**이 다르다.
