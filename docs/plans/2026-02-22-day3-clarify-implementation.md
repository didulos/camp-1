# Day 3: Clarify — Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Create the `day3-clarify` curriculum skill so AI Native Camp participants can learn all 3 clarify skills and build their own versions.

**Architecture:** SKILL.md (entry point + STOP PROTOCOL) + 5 reference files (block0~4), each with EXPLAIN/EXECUTE/QUIZ sections. Follows Day 4/5 pattern exactly: "해체하며 배우기" — experience existing skills first, then build your own.

**Tech Stack:** Markdown files, Claude Code Skills format, AskUserQuestion JSON for quizzes

---

### Task 1: Create SKILL.md

**Files:**
- Create: `.claude/skills/day3-clarify/SKILL.md`

**Step 1: Create the file with this exact content**

```markdown
---
name: day3-clarify
description: AI Native Camp Day 3 Clarify. 모호함의 3가지 유형을 이해하고 clarify:vague, clarify:unknown, clarify:metamedium을 직접 체험한 뒤 나만의 clarify 스킬 4종을 만든다. "3일차", "Day 3", "clarify", "요구사항 명확화", "모호함 해결" 요청에 사용.
---

# Day 3: Clarify — 모호함을 명확함으로

이 스킬이 호출되면 아래 **STOP PROTOCOL**을 반드시 따른다.

---

## 용어 정리

이 스킬에서 사용하는 핵심 용어:

| 용어 | 설명 |
|------|------|
| **clarify** | "명확히 하다". 모호한 것을 구체적인 것으로 바꾸는 과정 |
| **clarify:vague** | 요구사항이 흐릿할 때 — 반복 질문으로 명확한 스펙으로 만들기 |
| **clarify:unknown** | 전략/계획의 맹점 분석 — Known/Unknown 4분면 프레임워크 |
| **clarify:metamedium** | 내용(WHAT) vs 형식(HOW) 전환 — Alan Kay의 metamedium 개념 적용 |
| **Hypotheses as Options** | 가설을 선택지로 제시하는 질문법. "어떤 걸 원해요?" 대신 "A / B / C 중 어떤 건가요?" |
| **Known/Unknown 4분면** | 아는 것/모르는 것을 2×2로 나눈 전략 분석 도구. "모르는지도 모르는 것(Unknown Unknowns)"을 발견하는 것이 핵심 |
| **metamedium** | 내용(content)만 바꾸는 게 아니라 형식(medium) 자체를 바꾸는 것. Alan Kay가 제안한 개념 |
| **diminishing returns** | 같은 방법을 계속 쓸수록 효과가 줄어드는 현상. metamedium이 필요한 신호 |

---

## STOP PROTOCOL — 절대 위반 금지

> 이 프로토콜은 이 스킬의 최우선 규칙이다.
> 아래 규칙을 위반하면 수업이 망가진다.

### 각 블록은 반드시 2턴에 걸쳐 진행한다

```
┌─ Phase A (첫 번째 턴) ──────────────────────────────┐
│ 1. references/에서 해당 블록 파일의 EXPLAIN 섹션을 읽는다    │
│ 2. 기능을 설명한다                                        │
│ 3. references/에서 해당 블록 파일의 EXECUTE 섹션을 읽는다    │
│ 4. "지금 직접 실행해보세요"라고 안내한다                     │
│ 5. ⛔ 여기서 반드시 STOP. 턴을 종료한다.                    │
│                                                          │
│ ❌ 절대 하지 않는 것: 퀴즈 출제, QUIZ 섹션 읽기             │
│ ❌ 절대 하지 않는 것: AskUserQuestion 호출                  │
│ ❌ 절대 하지 않는 것: "실행해봤나요?" 질문                   │
└──────────────────────────────────────────────────────────┘

  ⬇️ 사용자가 돌아와서 "했어", "완료", "다음" 등을 입력한다

┌─ Phase B (두 번째 턴) ──────────────────────────────┐
│ 1. references/에서 해당 블록 파일의 QUIZ 섹션을 읽는다       │
│ 2. AskUserQuestion으로 퀴즈를 출제한다                     │
│ 3. 정답/오답 피드백을 준다                                 │
│ 4. 다음 블록으로 이동할지 AskUserQuestion으로 묻는다         │
│ 5. ⛔ 다음 블록을 시작하면 다시 Phase A부터.                │
└──────────────────────────────────────────────────────────┘
```

### 핵심 금지 사항 (절대 위반 금지)

1. **Phase A에서 AskUserQuestion을 호출하지 않는다** — 설명 + 실행 안내 후 바로 Stop
2. **Phase A에서 퀴즈를 내지 않는다** — QUIZ 섹션은 Phase B에서만 읽는다
3. **Phase A에서 "실행해봤나요?"를 묻지 않는다** — 사용자가 먼저 말할 때까지 기다린다
4. **한 턴에 EXPLAIN + QUIZ를 동시에 하지 않는다** — 반드시 2턴으로 나눈다

### 공식 문서 URL 출력 (절대 누락 금지)

모든 블록의 Phase A 시작 시, 해당 reference 파일 상단의 `> 공식 문서:` URL을 **반드시 그대로 출력**한다.

```
📖 공식 문서: [URL]
```

- reference 파일에 URL이 여러 개 있으면 전부 출력한다
- URL을 요약하거나 생략하지 않는다

### Phase A 종료 시 필수 문구

Phase A의 마지막에는 반드시 아래 형태의 문구를 출력하고 Stop한다:

```
---
👆 위 내용을 직접 실행해보세요.
실행이 끝나면 "완료" 또는 "다음"이라고 입력해주세요.
```

이 문구 이후에 어떤 도구 호출(AskUserQuestion 포함)이나 추가 텍스트도 출력하지 않는다.

---

## 소요 시간 가이드

| Block | 주제 | 예상 시간 |
|-------|------|-----------|
| 0 | 개념 이해 | ~10분 |
| 1 | clarify:vague 실습 + 만들기 | ~25분 |
| 2 | clarify:unknown 실습 + 만들기 | ~25분 |
| 3 | clarify:metamedium 실습 + 만들기 | ~25분 |
| 4 | 통합 스킬 완성 + 마무리 | ~15분 |
| **합계** | | **~100분** |

> Block 1~3이 각각 핵심 블록입니다. 참가자 속도에 따라 90~110분 소요될 수 있습니다.
> **Fast Track**: 시간이 부족하면 각 블록 EXECUTE의 "한 번에 만들기" 프롬프트를 활용하세요.

---

## 핵심 전략: 모호함을 해체하며 배우기

아래 방식으로 진행한다:

1. Block 0에서 모호함의 3가지 유형 프레임워크를 이해하고 clarify 3종의 역할을 파악한다
2. Block 1에서 clarify:vague를 직접 체험하고 나만의 vague 스킬을 만든다
3. Block 2에서 clarify:unknown을 직접 체험하고 나만의 unknown 스킬을 만든다
4. Block 3에서 clarify:metamedium을 직접 체험하고 나만의 metamedium 스킬을 만든다
5. Block 4에서 3개 스킬을 하나로 묶는 통합 clarify 스킬을 완성한다

> clarify 원본 스킬(vague/unknown/metamedium)은 플러그인으로 이미 설치되어 있다. 참가자는 이를 체험한 뒤 자기만의 버전을 만든다.

---

## 블록 특수 규칙

- **Block 0 (개념 이해)**: Phase A에서 모호함 3가지 유형 설명 + clarify:vague 빠른 체험 안내 → Stop. Phase B에서 3가지 시나리오 판단 퀴즈.
- **Block 1 (clarify:vague)**: Phase A에서 clarify:vague 체험 + 나만의 vague 스킬 작성 안내 → Stop. Phase B에서 Hypotheses as Options 설계 퀴즈.
- **Block 2 (clarify:unknown)**: Phase A에서 clarify:unknown 체험 + 나만의 unknown 스킬 작성 안내 → Stop. Phase B에서 vague vs unknown 구분 퀴즈.
- **Block 3 (clarify:metamedium)**: Phase A에서 clarify:metamedium 체험 + 나만의 metamedium 스킬 작성 안내 → Stop. Phase B에서 diminishing returns 퀴즈.
- **Block 4 (통합 스킬)**: Phase A에서 통합 clarify 스킬 작성 안내 → Stop. Phase B에서 종합 퀴즈 3문항 + 마무리. (가장 큰 성취 순간 — "여기까지 잘 해내셨습니다!" 격려)

---

## References 파일 맵

| 블록 | 파일 | 주제 |
|------|------|------|
| Block 0 | `references/block0-concept.md` | 모호함의 3가지 유형 + clarify 3종 개요 |
| Block 1 | `references/block1-vague.md` | clarify:vague 실습 + 나만의 스킬 만들기 |
| Block 2 | `references/block2-unknown.md` | clarify:unknown 실습 + 나만의 스킬 만들기 |
| Block 3 | `references/block3-metamedium.md` | clarify:metamedium 실습 + 나만의 스킬 만들기 |
| Block 4 | `references/block4-integration.md` | 통합 clarify 스킬 완성 + 마무리 |

> 파일 경로는 이 SKILL.md 기준 상대경로다.
> 각 reference 파일은 `## EXPLAIN`, `## EXECUTE`, `## QUIZ` 섹션으로 구성된다.

---

## 진행 규칙

- 한 번에 한 블록씩 진행한다
- "다음", "skip", 블록 번호/이름으로 이동한다
- 각 블록에서 생성한 스킬 파일은 Block 4에서 통합에 활용한다
- 참가자의 프로젝트에 `.claude/skills/` 아래에 스킬을 생성한다
- Claude Code 관련 질문이 오면 claude-code-guide 에이전트(내장 도구)로 답변한다. 답변 후 사용자가 직접 따라할 수 있게 단계별로 안내하고, 질문할 때는 AskUserQuestion을 사용한다. 내장 에이전트 답변이 부정확하다고 판단되면, 공식 문서를 `curl`로 파일에 저장한 뒤 Read 툴로 꼼꼼히 읽고 정확한 정보로 다시 답한다 (WebFetch는 요약/손실 위험이 있으므로 사용하지 않는다)

---

## 시작

스킬 시작 시 **먼저 최신 커리큘럼을 설치**한 뒤 블록을 선택한다.

### Step 1: 최신 스킬 설치

아래 명령어를 출력하고 Bash로 실행한다:

```bash
npx skills add ai-native-camp/camp-1 --agent claude-code --yes
```

실행 결과를 간략히 안내한다 (예: "스킬이 최신 버전으로 설치되었습니다").

### Step 2: 블록 선택

아래 테이블을 보여주고 AskUserQuestion으로 어디서 시작할지 물어본다.

| Block | 주제 | 내용 |
|-------|------|------|
| 0 | 개념 이해 | 모호함의 3가지 유형, clarify 3종 개요 |
| 1 | clarify:vague | 요구사항이 흐릿할 때 → 직접 체험 + 만들기 |
| 2 | clarify:unknown | 전략에 맹점이 있을 때 → 직접 체험 + 만들기 |
| 3 | clarify:metamedium | 방식 자체를 바꿔야 할 때 → 직접 체험 + 만들기 |
| 4 | 통합 스킬 | 3개를 하나로 묶는 나만의 clarify 완성 |

```json
AskUserQuestion({
  "questions": [{
    "question": "Day 3: Clarify\n\n어디서부터 시작할까요?",
    "header": "시작 블록",
    "options": [
      {"label": "처음부터 (Block 0)", "description": "모호함의 3가지 유형 개념부터 차근차근"},
      {"label": "vague 실습 (Block 1)", "description": "요구사항 명확화 스킬 체험 + 만들기부터"},
      {"label": "unknown 실습 (Block 2)", "description": "전략 맹점 분석 스킬 체험 + 만들기부터"},
      {"label": "metamedium 실습 (Block 3)", "description": "형식 전환 스킬 체험 + 만들기부터"}
    ],
    "multiSelect": false
  }]
})
```

> 시작 블록 선택 후 → 해당 블록의 Phase A부터 진행한다.
```

**Step 2: Verify**

파일이 생성되었는지 확인:
```bash
cat .claude/skills/day3-clarify/SKILL.md | head -5
```
Expected: `---` 로 시작하는 frontmatter 출력

**Step 3: Commit**
```bash
git add .claude/skills/day3-clarify/SKILL.md
git commit -m "feat: add day3-clarify SKILL.md entry point"
```

---

### Task 2: Create block0-concept.md

**Files:**
- Create: `.claude/skills/day3-clarify/references/block0-concept.md`

**Step 1: Create the file with this exact content**

```markdown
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
```

**Step 2: Verify**
```bash
grep -c "## EXPLAIN\|## EXECUTE\|## QUIZ" .claude/skills/day3-clarify/references/block0-concept.md
```
Expected: `3`

**Step 3: Commit**
```bash
git add .claude/skills/day3-clarify/references/block0-concept.md
git commit -m "feat: add day3-clarify block0 concept reference"
```

---

### Task 3: Create block1-vague.md

**Files:**
- Create: `.claude/skills/day3-clarify/references/block1-vague.md`

**Step 1: Create the file with this exact content**

```markdown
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

**정답: 1번.** "어떤 걸 원해요?"라는 열린 질문은 사용자가 모든 가능성을 스스로 떠올려야 해서 인지 부하가 높다. 선택지를 제시하면 "A / B / C 중 하나만 고르면 되니까" 훨씬 쉽다. 이것이 menus(메뉴판)가 "아무거나 드세요"보다 나은 이유와 같다.
```

**Step 2: Verify**
```bash
grep -c "## EXPLAIN\|## EXECUTE\|## QUIZ" .claude/skills/day3-clarify/references/block1-vague.md
```
Expected: `3`

**Step 3: Commit**
```bash
git add .claude/skills/day3-clarify/references/block1-vague.md
git commit -m "feat: add day3-clarify block1 vague reference"
```

---

### Task 4: Create block2-unknown.md

**Files:**
- Create: `.claude/skills/day3-clarify/references/block2-unknown.md`

**Step 1: Create the file with this exact content**

```markdown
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

### 최종 확인 + 테스트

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
```

**Step 2: Verify**
```bash
grep -c "## EXPLAIN\|## EXECUTE\|## QUIZ" .claude/skills/day3-clarify/references/block2-unknown.md
```
Expected: `3`

**Step 3: Commit**
```bash
git add .claude/skills/day3-clarify/references/block2-unknown.md
git commit -m "feat: add day3-clarify block2 unknown reference"
```

---

### Task 5: Create block3-metamedium.md

**Files:**
- Create: `.claude/skills/day3-clarify/references/block3-metamedium.md`

**Step 1: Create the file with this exact content**

```markdown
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
```

**Step 2: Verify**
```bash
grep -c "## EXPLAIN\|## EXECUTE\|## QUIZ" .claude/skills/day3-clarify/references/block3-metamedium.md
```
Expected: `3`

**Step 3: Commit**
```bash
git add .claude/skills/day3-clarify/references/block3-metamedium.md
git commit -m "feat: add day3-clarify block3 metamedium reference"
```

---

### Task 6: Create block4-integration.md

**Files:**
- Create: `.claude/skills/day3-clarify/references/block4-integration.md`

**Step 1: Create the file with this exact content**

```markdown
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
```

**Step 2: Verify**
```bash
grep -c "## EXPLAIN\|## EXECUTE\|## QUIZ" .claude/skills/day3-clarify/references/block4-integration.md
```
Expected: `3`

**Step 3: Commit**
```bash
git add .claude/skills/day3-clarify/references/block4-integration.md
git commit -m "feat: add day3-clarify block4 integration reference"
```

---

### Task 7: Update README.md

**Files:**
- Modify: `README.md`

**Step 1: Replace "coming soon" line for Day 3**

Find this line:
```
| 3 | *coming soon* | 요구사항 명확화 |
```

Replace with:
```
| 3 | `day3-clarify` | 모호함을 명확함으로 — clarify:vague / unknown / metamedium 3종 마스터 + 나만의 통합 스킬 만들기 |
```

**Step 2: Verify**
```bash
grep "day3-clarify" README.md
```
Expected: 위 라인 출력

**Step 3: Commit**
```bash
git add README.md
git commit -m "docs: mark day3-clarify as available in README"
```

---

### Task 8: Full integration check

**Step 1: Verify all files exist**
```bash
find .claude/skills/day3-clarify -type f | sort
```
Expected output:
```
.claude/skills/day3-clarify/SKILL.md
.claude/skills/day3-clarify/references/block0-concept.md
.claude/skills/day3-clarify/references/block1-vague.md
.claude/skills/day3-clarify/references/block2-unknown.md
.claude/skills/day3-clarify/references/block3-metamedium.md
.claude/skills/day3-clarify/references/block4-integration.md
```

**Step 2: Verify SKILL.md structure**
```bash
grep -c "STOP PROTOCOL\|References 파일 맵\|시작\|용어 정리" .claude/skills/day3-clarify/SKILL.md
```
Expected: `4`

**Step 3: Verify all reference files have 3 sections each**
```bash
for f in .claude/skills/day3-clarify/references/*.md; do
  count=$(grep -c "## EXPLAIN\|## EXECUTE\|## QUIZ" "$f")
  echo "$f: $count sections"
done
```
Expected: 모든 파일이 `3 sections`

**Step 4: Final commit**
```bash
git log --oneline -8
```
Expected: Task 1~7 커밋 8개가 보임
