---
name: my-review-day
description: 특정 Day 스킬의 SKILL.md를 읽고 requirements/review-dayN.md를 자동 생성한다. "/review-day", "리뷰 생성", "Day N 복습 파일" 요청에 사용.
---

# my-review-day

오늘 학습한 Day 스킬을 바탕으로 복습 문서를 자동 생성합니다.

---

## Step 1: 현황 파악

다음 두 가지를 동시에 확인하세요:

**A. 기존 리뷰 파일 목록**
```
requirements/ 디렉토리에서 review-day*.md 파일 목록 확인
```

**B. 사용 가능한 스킬 목록**
```
.claude/skills/ 디렉토리에서 day*/ 디렉토리 목록 확인
```

결과를 바탕으로 아직 리뷰 파일이 없는 Day를 찾아 사용자에게 제안하세요.

예시 출력:
```
📋 리뷰 현황
  ✅ Day 1: review-day1.md 존재
  ✅ Day 2: review-day2.md 존재
  ✅ Day 3: review-day3.md 존재
  ✅ Day 4: review-day4.md 존재
  ❌ Day 5: 리뷰 파일 없음  ← 생성 대상
  ❌ Day 6: 리뷰 파일 없음
```

---

## Step 2: 대상 Day 선택

AskUserQuestion으로 사용자에게 어떤 Day의 리뷰를 생성할지 선택받으세요.

선택지: 리뷰 파일이 없는 Day 목록 (최대 4개)

---

## Step 3: 스킬 내용 읽기

선택된 dayN에 해당하는 스킬을 읽습니다:

1. `.claude/skills/dayN-*/SKILL.md` 읽기
2. `.claude/skills/dayN-*/references/` 디렉토리가 있으면 block 파일들도 읽기
3. 다음 항목을 추출하세요:
   - **스킬 목표**: 무엇을 배우는 Day인가
   - **핵심 개념**: EXPLAIN 섹션의 주요 내용 (블록별)
   - **실습 내용**: EXECUTE 섹션의 단계들
   - **퀴즈**: QUIZ 섹션의 질문과 정답

---

## Step 4: 리뷰 파일 생성

다음 형식으로 `requirements/review-dayN.md`를 생성하세요:

```markdown
# Day N: [스킬 제목] — [핵심 주제] — 개념 복습

> 작성일: YYYY-MM-DD
> 원본: dayN-스킬명 교안 기반

---

## Block 0: [첫 번째 핵심 개념]

### 핵심 프레임

[ASCII 다이어그램 또는 핵심 구조 시각화]

### [비유 또는 실생활 연결]

[표 또는 설명]

### 핵심 흐름

[단계별 흐름 설명]

---

## Block 1: [두 번째 핵심 개념]

[위와 동일한 패턴으로 반복]

---

## 퀴즈 복습

### Q1. [질문]
**A**: [정답 + 해설]

### Q2. [질문]
**A**: [정답 + 해설]

---

## 한 줄 요약

> [Day N에서 배운 것의 핵심을 한 문장으로]
```

---

## Step 5: 완료 보고

생성된 파일 경로와 주요 내용을 사용자에게 보고하세요:

```
✅ requirements/review-dayN.md 생성 완료

📄 포함된 내용:
  - Block 수: N개
  - 퀴즈 문항: N개
  - 핵심 개념: [목록]

💡 다음 명령으로 확인할 수 있습니다:
  /review-day (다음 Day 리뷰 생성)
```
