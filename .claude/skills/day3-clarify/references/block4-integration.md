> 공식 문서: https://code.claude.com/docs/ko/skills

## EXPLAIN

Block 1~3에서 clarify 스킬 3종을 각각 만들었습니다. 이제 마지막 — 3개를 하나로 묶는 **통합 clarify 스킬**을 완성합니다.

### 통합 스킬의 구조

나만의 통합 clarify 스킬은 상황을 보고 자동으로 적절한 clarify를 추천합니다:

```
사용자가 상황을 설명한다
         ↓
통합 clarify 스킬이 3가지 신호를 판단한다:
  - 요청이 모호한가? → clarify:vague 로 안내
  - 계획에 맹점이 있는가? → clarify:unknown 으로 안내
  - 방식 자체를 바꿔야 하는가? → clarify:metamedium 으로 안내
         ↓
적합한 스킬을 추천하고 바로 실행한다
```

### 판단 로직 설계

통합 스킬이 물어볼 진단 질문:

| 질문 | 예 → | 아니오 → |
|------|------|---------|
| 이 요청/상황에서 WHAT이 불명확한가? | vague | 다음 질문 |
| 계획은 있지만 놓친 것이 있을 것 같은가? | unknown | 다음 질문 |
| 같은 방법의 효과가 줄어들고 있는가? | metamedium | 다시 진단 |

---

## EXECUTE

> **Fast Track**: "Block 1~3에서 만든 my-clarify-vague, my-clarify-unknown, my-clarify-metamedium 스킬을 참고해서 .claude/skills/my-clarify/SKILL.md를 만들어줘. 상황을 입력받아 3종 중 적합한 clarify를 추천하고 AskUserQuestion으로 상황 진단하는 통합 스킬로."

### Step 1: 통합 스킬 파일 생성

```
Block 1~3에서 만든 스킬들을 하나로 묶는 통합 스킬을 만들 거야.
.claude/skills/my-clarify/SKILL.md를 만들고 frontmatter를 추가해줘:
- name: my-clarify
- description: 상황을 보고 clarify:vague / clarify:unknown / clarify:metamedium 중 적합한 것을 추천하는 통합 스킬. "clarify", "모호해", "명확히", "어떻게 접근하지" 요청에 사용.
```

### Step 2: 상황 진단 질문 추가

```
SKILL.md에 상황 진단 섹션을 추가해줘.
AskUserQuestion으로 3가지를 물어보는 방식:
1. 현재 상황 유형 — 요청/계획/반복 작업 중 어떤 건지
2. 모호함의 증상 — 어떤 느낌인지
3. 원하는 결과 — 명확한 스펙/맹점 발견/새로운 방향 중 어떤 건지
각 답변에 따라 적합한 clarify 스킬을 추천한다.
```

### Step 3: 최종 확인 + 테스트

```
만들어진 my-clarify/SKILL.md 전체를 보여줘.
```

테스트:
```
/my-clarify

상황: "팀장이 '이번 워크샵 좀 새롭게 해봐'라고 했는데 어떻게 접근해야 할지 모르겠어"
```

---

## QUIZ

```json
AskUserQuestion({
  "questions": [{
    "question": "통합 clarify 스킬에서 상황 진단 시 가장 먼저 확인해야 할 것은?",
    "header": "Quiz 4-1",
    "options": [
      {"label": "WHAT이 불명확한지 (→ vague)", "description": "요청 자체가 모호하면 vague부터"},
      {"label": "계획이 있는지 없는지", "description": "계획 유무로 판단"},
      {"label": "사용자가 개발자인지 비개발자인지", "description": "사용자 유형으로 판단"}
    ],
    "multiSelect": false
  }, {
    "question": "오늘 Day 3에서 만든 나만의 스킬은 총 몇 개인가요?",
    "header": "Quiz 4-2",
    "options": [
      {"label": "3개 (vague, unknown, metamedium)", "description": "원본 3종과 동일"},
      {"label": "4개 (vague, unknown, metamedium, 통합)", "description": "Block 4에서 통합 스킬까지 완성"},
      {"label": "1개 (통합만)", "description": "통합 스킬만 만든 경우"}
    ],
    "multiSelect": false
  }, {
    "question": "clarify 3종 중 '모르는지도 모르는 것'을 다루는 스킬은?",
    "header": "Quiz 4-3",
    "options": [
      {"label": "clarify:unknown", "description": "Unknown Unknowns를 Unknown Knowns로 만드는 것이 목표"},
      {"label": "clarify:vague", "description": "WHAT을 명확히 하는 스킬"},
      {"label": "clarify:metamedium", "description": "형식을 전환하는 스킬"}
    ],
    "multiSelect": false
  }]
})
```

**정답:**
- Quiz 4-1: **1번.** WHAT이 불명확한지부터 확인. 그게 아니면 계획 맹점(unknown), 그것도 아니면 형식 전환(metamedium) 순서로 진단한다.
- Quiz 4-2: **2번.** Block 1(vague) + Block 2(unknown) + Block 3(metamedium) + Block 4(통합) = 총 4개.
- Quiz 4-3: **1번.** clarify:unknown의 핵심은 Known/Unknown 4분면에서 Unknown Unknowns(모르는지도 모르는 것)를 드러내는 것이다.

---

여기까지 완료하셨습니다!

오늘 Day 3에서 만든 스킬:
- `.claude/skills/my-clarify-vague/SKILL.md`
- `.claude/skills/my-clarify-unknown/SKILL.md`
- `.claude/skills/my-clarify-metamedium/SKILL.md`
- `.claude/skills/my-clarify/SKILL.md` (통합)

이 스킬들은 모호한 상황을 만날 때마다 즉시 꺼내 쓸 수 있는 나만의 도구가 되었습니다.
