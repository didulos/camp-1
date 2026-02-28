---
name: skill-sync-check
description: .claude/skills/day*/ 와 .agents/skills/day*/ 를 비교해 드리프트를 감지하는 명령어. "sync 확인", "교안 드리프트", "skill-sync-check" 요청에 사용.
---

## 목적

`.claude/skills/`에서 수정된 교안이 `.agents/skills/`(배포 스냅샷)에 반영되지 않으면
학생들이 최신 내용을 받지 못한다. 이 명령어는 두 디렉토리를 비교해 드리프트를 감지한다.

## 실행 흐름

### Step 1: 파일 목록 수집

아래 두 glob을 실행한다:

```bash
# .claude/skills/ 하위 모든 파일
find /home/didulos/camp-1/.claude/skills/day* -type f | sort

# .agents/skills/ 하위 모든 파일
find /home/didulos/camp-1/.agents/skills/ -type f | sort
```

### Step 2: 스킬 단위 비교

`.claude/skills/day*/` 와 `.agents/skills/day*/` 에 동일 스킬이 존재하는 경우:

1. `stat -c %Y <path>` 로 수정시간 비교
2. 파일 크기(`stat -c %s`) 비교로 빠른 이상 감지
3. 핵심 파일(SKILL.md, references/*.md) 변경 여부 확인

### Step 3: 결과 테이블 출력

아래 형식으로 출력한다:

```
| 스킬 | .claude 최종 수정 | .agents 최종 수정 | 상태 | 권장 조치 |
|------|-----------------|-----------------|------|----------|
| day1-onboarding | 2026-02-10 | 2026-02-10 | ✅ IN SYNC | - |
| day5-fetch-and-digest | 2026-02-28 | 2026-02-20 | ⚠️ NEEDS SYNC | cp -r 후 커밋 |
| day6-prd-submit | 2026-02-28 | (없음) | ❌ MISSING | .agents/에 추가 |
```

### Step 4: 동기화 필요 항목이 있으면

각 항목에 대해 실행할 명령어를 제안한다:

```bash
# NEEDS SYNC 예시:
cp -r .claude/skills/day5-fetch-and-digest .agents/skills/day5-fetch-and-digest
git add .agents/skills/day5-fetch-and-digest/
git commit -m "chore: sync day5-fetch-and-digest to .agents deployment snapshot"

# MISSING 예시:
cp -r .claude/skills/day6-prd-submit .agents/skills/
git add .agents/skills/day6-prd-submit/
git commit -m "feat: add day6-prd-submit to .agents deployment snapshot"
```

AskUserQuestion으로 실제로 동기화를 실행할지 묻는다.

## 참고

- 개인 스킬(`my-*`)은 현재 `.agents/`에 배포하지 않음 — 이 명령어는 `day*` 스킬만 대상으로 함
- CLAUDE.md 라인: "When modifying `.claude/skills/`, check if `.agents/skills/` also needs syncing."
