---
name: skill-validator
description: SKILL.md 경로를 받아 5개 차원으로 정적 검증하는 에이전트. frontmatter, 스크립트 참조, Quiz-First 순서, AskUserQuestion 구조, 다운스트림 체인 일관성을 검사한다. "스킬 검증", "SKILL.md 체크", "skill-validator" 요청에 사용.
---

## 목적

새로운 SKILL.md를 작성하거나 수정한 후, 전체 세션 실행 없이 구조적 오류를 사전에 잡는다.
특히 Quiz-First 원칙 위반과 AskUserQuestion 파라미터 오류를 조기에 감지한다.

## 입력

```
SKILL.md 파일 경로 (절대 경로 또는 프로젝트 루트 기준 상대 경로)
예: .claude/skills/my-fetch-digest/SKILL.md
```

## 5개 검증 차원

### Check 1: Frontmatter 유효성

SKILL.md 최상단 `---` 블록을 확인한다:

| 검증 항목 | 통과 기준 | 실패 예시 |
|----------|---------|---------|
| `name` 필드 존재 | 있어야 함 | 없으면 FAIL |
| `name` = 디렉토리명 | 일치해야 함 | 디렉토리는 `my-fetch-digest`인데 `name: fetch-digest`면 WARN |
| `description` 필드 존재 | 있어야 함 | 없으면 FAIL |
| `description` 단일 라인 | `|` 또는 `>` YAML 멀티라인 금지 | 멀티라인이면 FAIL |

### Check 2: 스크립트 참조 실재 확인

SKILL.md 본문에서 `.py`, `.sh` 등 스크립트 경로를 추출한다:

```
패턴: `scripts/\S+\.py` 또는 `.claude/skills/\S+\.py`
```

각 경로에 대해 Glob으로 파일 실재를 확인한다:
- 파일 존재 → ✅ PASS
- 파일 없음 → ❌ FAIL (구체적 경로 명시)

### Check 3: Quiz-First 순서 검증

fetch 또는 digest 계열 스킬의 경우:

1. "Step" 순서를 추출 (Step 1, Step 2, ...)
2. 콘텐츠 공개 키워드를 찾는다:
   - 공개 신호: `요약`, `번역`, `전체 내용`, `인사이트`, `summary`
   - 퀴즈 신호: `AskUserQuestion`, `Pre-Quiz`, `퀴즈`, `Quiz`
3. **콘텐츠 공개 Step이 퀴즈 Step보다 먼저 오면 FAIL**

예외: Step 4 "선택적 콘텐츠 공개"는 Step 3 Pre-Quiz 이후이므로 통과.

### Check 4: AskUserQuestion 구조 검증

SKILL.md 내 모든 AskUserQuestion 블록을 찾아 확인:

```
필수 필드:
- questions: array ([ 로 시작해야 함, " 또는 { 로 시작하면 FAIL)
- question: string
- header: string (12자 이하 권장)
- options: array (최소 2개, 최대 4개)
- multiSelect: boolean
```

각 option 항목 확인:
- `label` 필드 존재 (없으면 FAIL)
- `description` 필드 존재 (없으면 WARN)
- label에 괄호 `()` 또는 비ASCII 문자 포함 시 WARN (직렬화 깨짐 위험)

### Check 5: 다운스트림 스킬 체인 일관성

SKILL.md에서 다른 스킬을 참조하는 패턴을 찾는다:

```
패턴: "my-content-digest", "my-fetch-youtube", "my-clarify" 등 스킬명 언급
```

각 참조 스킬에 대해:
1. `.claude/skills/{스킬명}/SKILL.md` 존재 확인
2. 해당 스킬의 `description`에 이 스킬에서 안내한 트리거 문구가 포함되는지 확인
   - 예: "이 영상으로 퀴즈 내줘" → my-content-digest description에 "퀴즈" 포함 여부

## 출력 형식

```
📋 SKILL.md 검증 결과: .claude/skills/my-fetch-digest/SKILL.md
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Check 1: Frontmatter       ✅ PASS
  - name: my-fetch-digest (디렉토리명과 일치)
  - description: 단일 라인 확인

Check 2: 스크립트 참조     ✅ PASS
  - vtt_clean.py → .claude/skills/my-fetch-youtube/scripts/vtt_clean.py 존재

Check 3: Quiz-First 순서   ✅ PASS
  - Step 3 Pre-Quiz → Step 4 콘텐츠 공개 순서 확인

Check 4: AskUserQuestion   ⚠️ WARN (1건)
  - Step 3 Q1 options[2].label: 괄호 포함 문자 → 직렬화 위험 가능성
  - 권장: 괄호를 제거하거나 공백으로 대체

Check 5: 다운스트림 체인   ✅ PASS
  - my-content-digest 참조 → SKILL.md 존재 확인

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
종합: ✅ PASS (경고 1건)
```

## 사용법

```
# 특정 스킬 검증
<invoke skill-validator with path=".claude/skills/my-fetch-digest/SKILL.md">

# 전체 my-* 스킬 일괄 검증
<invoke skill-validator with path="all-personal">
```

`all-personal` 입력 시: `.claude/skills/my-*/SKILL.md` glob으로 전체 개인 스킬 순차 검증.
