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
