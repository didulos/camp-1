> 공식 문서: https://code.claude.com/docs/ko/skills

## EXPLAIN

Block 1에서 WHAT을 명확히 하는 법(vague), Block 2에서 모르는 것을 찾는 법(unknown)을 배웠습니다. 이번엔 가장 근본적인 전환 — "방식 자체를 바꾸는" **clarify:metamedium**입니다.

### metamedium이란?

컴퓨터 과학자 Alan Kay가 제안한 개념입니다.

```
medium    = 형식, 방법, 도구
metamedium = 형식 자체를 다루는 능력 — 어떤 형식도 만들 수 있는 형식
```

실용적으로 풀면:

```
일반 개선: 같은 방법으로 더 잘하기  →  내용(content)을 바꿈
metamedium: 방법 자체를 바꾸기      →  형식(medium)을 바꿈
```

### 언제 필요한가? — diminishing returns 신호

아래 신호가 보이면 metamedium을 생각해야 합니다:

| 신호 | 의미 |
|------|------|
| 열심히 하는데 효과가 줄어든다 | 내용 개선의 한계 도달 |
| 같은 방식이 안 먹힌다 | 새로운 medium 필요 |
| "더 잘해야 해"가 아니라 "다르게 해야 해" | metamedium 전환 시점 |

**예시:**
- 매월 같은 형식의 보고서 → 아무도 안 읽음 → 형식 자체를 바꿔야 (대시보드? 영상? 1페이지 요약?)
- 같은 방식으로 계속 훈련 → 참여도 저하 → 훈련 방식 자체를 바꿔야

### SKILL.md를 3단계로 만든다

| 단계 | 내용 | 하는 일 |
|------|------|---------|
| Step 1 | frontmatter | 스킬 이름, 설명, 트리거 키워드 |
| Step 2 | diminishing returns 진단 | 언제 metamedium이 필요한지 |
| Step 3 | 형식 대안 제시 방법 | 새로운 medium 옵션을 어떻게 제시하는지 |

---

## EXECUTE

> **Fast Track**: "clarify:metamedium 원본 스킬을 참고해서 .claude/skills/my-clarify-metamedium/SKILL.md를 만들어줘. diminishing returns 진단 + 형식 대안 제시(최소 3가지) + Alan Kay 개념 포함해서."

### 준비: clarify:metamedium 원본 체험

```
/clarify:metamedium

상황: "매주 팀 미팅을 하는데 점점 참여도가 떨어집니다.
미팅 내용을 더 재미있게 만들려고 노력 중인데 별 효과가 없어요."
```

어떻게 "내용 개선"이 아니라 "형식 전환" 방향으로 질문하는지 주목하세요.

### Step 1: 파일 생성 + frontmatter

```
.claude/skills/my-clarify-metamedium/SKILL.md를 만들고 frontmatter를 추가해줘:
- name: my-clarify-metamedium
- description: 같은 방법의 효과가 줄어들 때 형식(medium) 자체를 전환하는 관점을 제시하는 스킬. "형식을 바꿔볼까", "같은 방식이 안 먹혀", "새로운 포맷", "diminishing returns" 요청에 사용.
```

### Step 2: diminishing returns 진단 섹션 추가

```
SKILL.md에 diminishing returns 신호 진단 섹션을 추가해줘.
아래 3가지 신호를 확인하는 질문 방식 포함:
1. 현재 방식을 얼마나 오래 써왔는가?
2. 같은 노력 대비 효과가 줄어들고 있는가?
3. "더 잘하기"로 해결되지 않는 느낌이 있는가?
```

### Step 3: 형식 대안 제시 방법 추가

```
SKILL.md에 형식 대안 제시 방법을 추가해줘.
현재 medium을 파악한 뒤, 최소 3가지 대안 medium을 가설로 제시:
예시 — 보고서(현재) → 대시보드 / 영상 요약 / 1페이지 요약 (대안)
각 대안의 장단점과 전환 비용도 함께 제시.
```

### 최종 확인 + 테스트

```
만들어진 my-clarify-metamedium/SKILL.md 전체를 보여줘.
```

---

## QUIZ

```json
AskUserQuestion({
  "questions": [{
    "question": "6개월 동안 매달 같은 형식으로 안전 점검 보고서를 냈는데, 관리자들이 점점 읽지 않습니다. 어떤 신호인가요?",
    "header": "Quiz 3",
    "options": [
      {"label": "보고서 내용의 품질 문제 → clarify:vague로 요구사항 재확인", "description": "내용이 불명확해서 읽지 않는 것"},
      {"label": "보고서 계획의 맹점 → clarify:unknown으로 맹점 발굴", "description": "놓친 정보가 있는 것"},
      {"label": "diminishing returns → clarify:metamedium으로 형식 전환", "description": "같은 형식을 오래 쓸수록 효과가 줄어드는 신호"}
    ],
    "multiSelect": false
  }]
})
```

**정답: 3번.** 내용이 아무리 좋아도 같은 형식을 반복하면 독자가 익숙해져서 주목도가 떨어진다. 이것이 diminishing returns다. 이때는 내용을 더 잘 쓰는 것(content 개선)이 아니라, 형식 자체를 바꾸는 것(medium 전환)이 해결책이다.
