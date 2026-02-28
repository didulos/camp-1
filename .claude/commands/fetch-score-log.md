---
name: fetch-score-log
description: my-fetch-digest 또는 my-content-digest 퀴즈 점수를 requirements/learning-scores.md에 기록하는 명령어. "점수 기록", "quiz log", "fetch-score-log" 요청 또는 퀴즈 완료 후 사용.
---

## 목적

`my-fetch-digest`와 `my-content-digest` 실행 결과로 나오는 퀴즈 점수를
`requirements/learning-scores.md`에 누적 기록해 학습 진행을 추적한다.

## 인자 형식

```
/fetch-score-log [total_score/max] [url_or_title] [optional_note]
```

예시:
```
/fetch-score-log 11/12 "https://youtu.be/Pb3kQkksD8s" "자청 월1억 6단계"
/fetch-score-log 9/9 "@garrytan/status/1234" "AI 에이전트 시대 개발자 역할"
```

## 실행 흐름

### Step 1: 인자 파싱

인자가 제공되지 않으면 AskUserQuestion으로 입력받는다:

| 항목 | 설명 | 예시 |
|------|------|------|
| 점수 | Pre-Quiz 포함 총점 / 최대점 | `11/12` |
| URL 또는 제목 | 학습한 콘텐츠 식별자 | URL 또는 짧은 제목 |
| 메모 (선택) | 핵심 인사이트 한 줄 | `절대가치+소비자이론` |

### Step 2: learning-scores.md 존재 확인

파일이 없으면 헤더를 포함해 생성한다:

```markdown
# Learning Scores

퀴즈 학습 기록 — my-fetch-digest / my-content-digest 실행 결과

| 날짜 | 콘텐츠 | Pre-Quiz | 본 퀴즈 | 총점 | 메모 |
|------|--------|----------|---------|------|------|
```

### Step 3: 점수 분해

`N/12` 형식이면 자동 분해:
- Pre-Quiz = 총점에서 본 퀴즈(9점 만점) 제외한 나머지
- 본 퀴즈 = min(총점, 9)

`N/9` 형식이면 Pre-Quiz 없음으로 기록.

### Step 4: 행 추가

```markdown
| 2026-02-28 | youtu.be/Pb3kQkksD8s | 3/3 | 8/9 | 11/12 | 자청 월1억 6단계 — 절대가치이론 |
```

파일 끝에 행을 추가하고 확인 메시지를 출력한다:

```
✅ 점수 기록 완료: 11/12 — youtu.be/Pb3kQkksD8s
   requirements/learning-scores.md 에 저장됨
```

### Step 5: 누적 통계 출력 (선택)

5개 이상 기록이 쌓였을 때 간단한 통계를 보여준다:

```
📊 학습 현황:
  - 총 학습 수: 5회
  - 평균 점수: 10.4/12 (86.7%)
  - Pre-Quiz 평균: 2.6/3 (86.7%)
  - 최고 점수: 12/12 (1회)
```

## 파일 경로

`/home/didulos/camp-1/requirements/learning-scores.md`
