> 공식 문서: https://code.claude.com/docs/ko/skills

## EXPLAIN

Block 0에서 모호함의 3가지 유형을 배웠습니다. 이제 첫 번째 — "요구사항이 흐릿할 때" 쓰는 **clarify:vague**를 깊이 배우고 나만의 버전을 만듭니다.

### clarify:vague가 하는 일

모호한 요청을 받으면:

1. **진단** — 어떤 부분이 불명확한지 파악
2. **가설 질문** — "어떤 걸 원해요?" 대신 "A / B / C 중 어떤 건가요?"로 질문
3. **Before/After 요약** — 원래 요청과 명확해진 스펙을 비교해서 보여줌

### 핵심 원리: Hypotheses as Options

```
BAD  (열린 질문): "어떤 로그인 방식을 원하세요?"
                  → 사용자가 옵션을 떠올려야 함, 인지 부하 높음

GOOD (가설 제시): "OAuth(구글/깃헙) / 이메일+비밀번호 / 매직링크 중 어떤 건가요?"
                  → 선택만 하면 됨, 인지 부하 낮음
```

비유하면: 식당에서 "뭐 드시겠어요?"(BAD)가 아니라 메뉴판을 보여주는 것(GOOD)입니다.

### SKILL.md를 4단계로 만든다

| 단계 | 내용 | 하는 일 |
|------|------|---------|
| Step 1 | frontmatter (이름표) | 스킬 이름, 설명, 트리거 키워드 |
| Step 2 | 진단 방법 | 모호함을 어떻게 파악하는지 |
| Step 3 | 가설 질문 규칙 | Hypotheses as Options 적용 방법 |
| Step 4 | Before/After 요약 | 명확화 전후를 어떻게 보여주는지 |

---

## EXECUTE

> **안심하세요**: 아래 프롬프트를 Claude에게 복사해서 붙여넣기만 하면 됩니다.

> **Fast Track**: 시간이 부족하면 아래 단계별 대신 이 한 프롬프트로 한번에 만들 수 있습니다:
> "clarify:vague 원본 스킬을 참고해서 .claude/skills/my-clarify-vague/SKILL.md를 만들어줘. Hypotheses as Options 원리 + Phase 1~4 프로토콜(진단→질문→요약→저장) + 5~8개 질문 제한 포함해서."

### 준비: clarify:vague 원본 체험

먼저 원본 스킬을 직접 실행해보세요:

```
/clarify:vague

요청: "우리 팀 온보딩 프로세스 좀 개선해줘"
```

Claude의 질문 방식을 잘 관찰하세요. 어떻게 가설을 선택지로 제시하는지 주목합니다.

### Step 1: 파일 생성 + frontmatter

```
나만의 clarify-vague 스킬을 만들 거야.
.claude/skills/my-clarify-vague/SKILL.md 파일을 생성하고 frontmatter를 추가해줘:
- name: my-clarify-vague
- description: 요구사항이 모호할 때 반복 질문으로 명확한 스펙을 만드는 스킬. "요구사항 명확히", "뭘 원하는 건지", "clarify", "요청이 모호해" 요청에 사용.
```

### Step 2: 진단 섹션 추가

```
SKILL.md에 진단 방법 섹션을 추가해줘.
모호한 요청을 받았을 때 어떤 부분이 불명확한지 파악하는 방법:
- Scope 불명확 (전체 대상? 일부만?)
- Behavior 불명확 (성공/실패 시 어떻게?)
- Constraints 불명확 (시간, 성능, 비용 제약?)
- Priority 불명확 (필수인지 선택인지?)
```

### Step 3: 가설 질문 규칙 추가

이 스킬의 핵심입니다.

```
SKILL.md에 질문 규칙 섹션을 추가해줘:
1. 항상 가설(Hypotheses)을 선택지로 제시 — 열린 질문 금지
2. 한 번에 최대 4개 질문만 (AskUserQuestion 제한)
3. 총 5~8개 질문으로 마무리 — 그 이상은 피로감
4. 각 선택지에는 label(짧은 이름)과 description(설명) 포함
```

### Step 4: Before/After 요약 형식 추가

```
SKILL.md에 Before/After 요약 섹션을 추가해줘.
명확화 완료 후 보여줄 형식:

## 요구사항 명확화 요약
### Before (원래 요청)
"[원문 그대로]"
### After (명확해진 스펙)
- 목표: [구체적인 설명]
- 범위: [포함/제외]
- 제약: [제한사항]
- 완료 기준: [어떻게 확인?]
```

### 최종 확인 + 테스트

```
만들어진 my-clarify-vague/SKILL.md 전체 내용을 보여줘.
```

> **테스트**: "/my-clarify-vague" 로 직접 실행해서 모호한 요청을 주어보세요.

---

## QUIZ

```json
AskUserQuestion({
  "questions": [{
    "question": "clarify:vague에서 \"Hypotheses as Options\" 원리를 쓰는 이유는?",
    "header": "Quiz 1",
    "options": [
      {"label": "사용자의 인지 부하를 줄이기 위해", "description": "선택지를 제시하면 직접 생각해낼 필요 없이 고르기만 하면 됨"},
      {"label": "Claude가 더 정확한 답을 얻기 위해", "description": "AI의 이해도를 높이는 것이 목적"},
      {"label": "질문 수를 줄이기 위해", "description": "효율성을 높이는 것이 주 목적"}
    ],
    "multiSelect": false
  }]
})
```

**정답: 1번.** "어떤 걸 원해요?"라는 열린 질문은 사용자가 모든 가능성을 스스로 떠올려야 해서 인지 부하가 높다. 선택지를 제시하면 "A / B / C 중 하나만 고르면 되니까" 훨씬 쉽다. 이것이 메뉴판이 "아무거나 드세요"보다 나은 이유와 같다.
