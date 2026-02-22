> 공식 문서: https://code.claude.com/docs/ko/skills

## EXPLAIN

Block 0에서는 "모호함"이 왜 문제인지, 그리고 3가지 clarify 스킬이 각각 어떤 모호함을 해결하는지 이해합니다.

### 모호함의 3가지 유형

실무에서 막히는 상황은 대부분 세 가지 중 하나입니다.

```
┌─────────────────────────────────────────────────────────┐
│  유형 1: 요구사항이 흐릿하다  →  clarify:vague            │
│  "로그인 기능 추가해줘" — 어떤 방식? 어떤 조건?             │
│                                                         │
│  유형 2: 전략에 맹점이 있다   →  clarify:unknown          │
│  "이 계획 괜찮아 보여?" — 내가 모르는 걸 모른다             │
│                                                         │
│  유형 3: 방식 자체가 틀렸다   →  clarify:metamedium       │
│  "열심히 하는데 효과가 없어" — 더 잘하는 게 아니라 다르게    │
└─────────────────────────────────────────────────────────┘
```

**비유로 이해하기**

소방안전관리자 업무 상황으로 생각해보세요:

- **vague**: 상사가 "점검 보고서 좀 정리해줘"라고 했을 때 — 어떤 형식? 언제까지? 어느 시설? 이걸 명확히 하는 것
- **unknown**: 새 건물 안전 계획을 세울 때 — "내가 뭘 놓치고 있는지조차 모른다"를 발견하는 것
- **metamedium**: 매달 같은 방식으로 훈련해도 효과가 줄어들 때 — 훈련 방식 자체를 바꾸는 것

### 언제 어떤 스킬을 쓸까?

| 상황 | 신호 | 쓸 스킬 |
|------|------|---------|
| 요청이 모호해서 어디서부터 시작할지 모른다 | "좀 더 구체적으로 말씀해주세요" | clarify:vague |
| 계획은 있는데 뭔가 빠진 느낌 | "뭘 모르는지 모르겠어" | clarify:unknown |
| 열심히 하는데 효과가 없거나 줄어든다 | "이 방식이 맞는 건지 의문" | clarify:metamedium |

---

## EXECUTE

아래 순서대로 따라해보세요.

### Step 1. 세 스킬이 설치되어 있는지 확인

Claude Code에서 아래를 입력하세요:

```
설치된 스킬 목록에서 clarify로 시작하는 스킬들을 보여줘
```

`clarify:vague`, `clarify:unknown`, `clarify:metamedium` 세 개가 보이면 다음 단계로 진행합니다.

### Step 2. clarify:vague 빠른 체험

아래 상황을 Claude에게 주고 `/clarify:vague`를 실행해보세요:

```
/clarify:vague

요청: "업무 자동화 도구 만들어줘"
```

Claude가 어떤 질문을 하는지 지켜보세요. 질문의 방식이 "어떤 걸 원해요?" (열린 질문)가 아니라 "A / B / C 중 어떤 건가요?" (가설 제시) 형태인지 주목하세요.

### Step 3. 3가지 시나리오 분류 연습

다음 3가지 상황 중 어떤 clarify를 써야 할지 생각해보세요 (Phase B 퀴즈 준비):

1. 팀장이 "이번 달 보고서 좀 깔끔하게 만들어줘"라고 함
2. 신규 프로젝트 계획서를 검토받으러 갔는데 뭔가 중요한 걸 빠뜨린 것 같음
3. 매주 같은 방식으로 미팅을 하는데 참여도가 점점 떨어짐

---

## QUIZ

```json
AskUserQuestion({
  "questions": [{
    "question": "팀장이 \"이번 달 보고서 좀 깔끔하게 만들어줘\"라고 했습니다. 어떤 clarify를 써야 할까요?",
    "header": "Quiz 0-1",
    "options": [
      {"label": "clarify:vague", "description": "요청이 모호함 — 형식, 범위, 기준이 불명확"},
      {"label": "clarify:unknown", "description": "보고서 계획에 맹점이 있을 수 있음"},
      {"label": "clarify:metamedium", "description": "보고서 방식 자체를 바꿔야 함"}
    ],
    "multiSelect": false
  }, {
    "question": "매주 같은 방식으로 안전 교육을 하는데 참여도와 이해도가 점점 떨어집니다. 어떤 clarify를 써야 할까요?",
    "header": "Quiz 0-2",
    "options": [
      {"label": "clarify:vague", "description": "교육 요구사항이 모호해서"},
      {"label": "clarify:unknown", "description": "교육 계획의 맹점을 찾아야 해서"},
      {"label": "clarify:metamedium", "description": "교육 방식(medium) 자체를 바꿔야 하는 신호"}
    ],
    "multiSelect": false
  }]
})
```

**정답:**
- Quiz 0-1: **clarify:vague** — "깔끔하게"가 무엇을 의미하는지, 어떤 보고서인지, 언제까지인지 등 WHAT이 불명확하다.
- Quiz 0-2: **clarify:metamedium** — 열심히 해도 효과가 줄어드는 것은 diminishing returns의 신호. 내용을 개선하는 게 아니라 형식 자체를 바꿔야 한다.
