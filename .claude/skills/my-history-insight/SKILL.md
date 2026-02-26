---
name: my-history-insight
description: Claude Code 세션 히스토리를 분석하여 인사이트를 추출한다. 분석된 세션 수, 추출된 인사이트, 흥미로운 패턴 3섹션으로 결과를 제시한다. "/history-insight", "세션 분석", "히스토리 인사이트", "내 사용 패턴" 요청에 사용.
---

# my-history-insight

`~/.claude/projects/` 에 쌓인 세션 JSONL 파일을 분석하여 3가지 핵심 정보를 제시합니다:

1. **분석된 세션 수** — 날짜별 활동 분포 포함
2. **추출된 인사이트** — 가장 많이 쓴 도구, 평균 세션 길이, 대화 비율 등
3. **흥미로운 패턴** — 워크플로우 스타일, 학습 공백, 집중 세션 등

## 실행 흐름

### Step 1: 분석 범위 선택

`AskUserQuestion`으로 사용자에게 범위를 물어봅니다:

- **현재 프로젝트만** — `~/.claude/projects/-home-didulos-camp-1/` 의 세션만 분석
- **모든 세션** — `~/.claude/projects/` 하위 전체 분석

### Step 2: 분석 스크립트 실행

선택에 따라 아래 명령을 Bash로 실행합니다:

```bash
# 현재 프로젝트만
python3 /home/didulos/camp-1/.claude/skills/my-history-insight/scripts/history_insight.py --scope current

# 모든 세션
python3 /home/didulos/camp-1/.claude/skills/my-history-insight/scripts/history_insight.py --scope all
```

### Step 3: 결과 제시

스크립트 출력을 그대로 사용자에게 보여줍니다. 3개 섹션이 순서대로 출력됩니다.

### Step 4: 자유 질문 안내

결과 출력 후, 사용자에게 추가 질문을 유도합니다:

> "이 분석 결과에서 궁금한 점이 있으면 자유롭게 질문해주세요."
>
> 예시:
> - "가장 긴 세션에서 무슨 작업을 했어?"
> - "이 패턴을 바탕으로 워크플로우 개선 제안을 해줘"
> - "내가 자주 하는 실수 패턴이 있을까?"

사용자가 추가 질문을 하면, 세션 파일을 직접 읽거나 스크립트 결과를 기반으로 답변합니다.
