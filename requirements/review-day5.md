# Day 5: Fetch & Digest — 콘텐츠를 내 것으로 만드는 스킬 — 개념 복습

> 작성일: 2026-02-28
> 원본: day5-fetch-and-digest 교안 기반

---

## Block 0: 콘텐츠 소화 파이프라인 + 스킬 체이닝

### 핵심 프레임

```
외국 레스토랑 비유:

[메뉴 가져오기]   [번역하기]        [소화하기]
      Fetch    →   Translate    →    Digest

  트윗/YouTube     요약-인사이트-    퀴즈-학습으로
  URL 입력         전체 번역         내 것으로 만들기
```

### 오늘 만든 3개 스킬

| 스킬 | 역할 | 핵심 기술 |
|------|------|----------|
| **my-fetch-tweet** | X/Twitter URL → 요약-인사이트-번역 | FxEmbed API |
| **my-fetch-youtube** | YouTube URL → 자막 추출 → 보정 → 번역 | yt-dlp + Web Search |
| **my-content-digest** | 가져온 콘텐츠 → 퀴즈-학습 | Quiz-First 학습법 |

### 스킬 체이닝 (공장 생산라인 비유)

```
[URL 입력]
    │
    ▼
[fetch-tweet / fetch-youtube]   ← 원문 추출 + 번역
    │
    ▼
[content-digest]                ← Quiz-First 학습
    │
    ▼
[내 것이 된 콘텐츠]
```

각 스킬이 독립적으로 존재하면서, 앞 스킬의 결과물을 다음 스킬이 받아 처리한다.

### 번역 파이프라인 — 전체를 바로 보지 않는 이유

```
1단계: 요약 (3-5문장)
       "이 콘텐츠가 뭘 말하는지 30초 만에 파악"
         ↓
2단계: 인사이트 (3개)
       "핵심 메시지 + 시사점 + 내게 어떤 의미"
         ↓
3단계: 전체 번역
       "원문 전체를 읽고 싶을 때만"
```

> 전체 번역부터 보면 핵심을 놓치기 쉽다. 요약으로 핵심을 잡은 뒤 읽으면 이해도가 훨씬 높아진다.

---

## Block 1: fetch-tweet — FxEmbed API 활용

### 핵심 기술: URL 변환만으로 JSON 응답 획득

```
입력: https://x.com/garrytan/status/123456
변환: https://api.fxtwitter.com/garrytan/status/123456
      └── 도메인만 바꾸면 로그인 없이 JSON 응답
```

### 추출 필드

| 필드 | JSON 경로 | 설명 |
|------|-----------|------|
| 트윗 본문 | `tweet.text` | 원문 텍스트 |
| 작성자 | `tweet.author.name` / `screen_name` | 이름 / @핸들 |
| 인게이지먼트 | `tweet.likes` / `retweets` / `views` | 반응 수치 |
| 인용 트윗 | `tweet.quote` | 인용된 원본 (있는 경우) |

### SKILL.md 구성 4단계

```
Step 1: frontmatter  →  스킬 이름표 (name + description + 트리거 키워드)
Step 2: API 연동     →  FxEmbed URL 변환 규칙 + JSON 필드
Step 3: 번역 파이프라인  →  요약 → 인사이트 → 전체 번역
Step 4: WebFetch Fallback  →  스크립트 없어도 동작하는 대안
```

---

## Block 2: fetch-youtube — yt-dlp + Web Search 보정

### 트윗 vs YouTube 차이

| 항목 | 트윗 | YouTube |
|------|------|---------|
| 텍스트 길이 | 짧다 (280자) | 길다 (수천 단어) |
| 데이터 소스 | API 한 번 | 자막 추출 + 메타데이터 |
| 정확도 문제 | 없음 | **자동 자막 오류** |
| 처리 방식 | 메인 세션 | Task Agent (긴 영상) |

### 자동 자막 오류 → Web Search 보정

```
자동 자막 문제:
  "Claude" → "Cloud"로 잘못 인식
  "Anthropic" → "앤트로피"로 잘못 인식

보정 흐름:
  1. 메타데이터(title + description)에서 키워드 추출 (5-10개)
     └── 고유명사, 전문 용어, 약어
  2. 키워드로 WebSearch 병렬 실행
     └── "{키워드} 정확한 표기"
  3. 검색 결과로 자막 오류 교정 + 보정 내역 기록
```

### yt-dlp 자막 추출 명령어

```bash
yt-dlp --write-auto-sub --sub-lang "ko,en" --skip-download \
  --convert-subs vtt -o "/tmp/%(id)s" "{URL}"
```

- `--skip-download`: 영상 파일은 다운로드하지 않음 (자막만)
- `-o "/tmp/%(id)s"`: 영상 ID를 파일명으로 → 충돌 방지
- VTT 정제: `scripts/vtt_clean.py`로 타임스탬프/태그/중복 제거

---

## Block 3: content-digest — Quiz-First 학습법

### 왜 "퀴즈부터"인가?

```
❌ 일반적 순서:  요약 읽기  →  퀴즈 풀기
✅ Quiz-First:  퀴즈 먼저  →  틀린 부분 확인  →  선택적으로 읽기
```

**근거:**
- **Pretesting Effect** (Richland et al.): 학습 전 테스트가 기억력을 **9-12% 향상**
- **Information Gap Theory** (Loewenstein, 1994): 오답 → 호기심 → 도파민 → 기억 강화

### 전체 흐름

```
콘텐츠 받기
    │
    ▼
Pre-Quiz (3문제)  ←  요약 보기 전에 퀴즈부터!
    │
    ▼
선택적 콘텐츠 제공
  ├── 틀린 문제 관련 섹션만    (권장)
  ├── 핵심 인사이트 3개
  ├── 전체 요약 + 인사이트
  └── 바로 본 퀴즈로
    │
    ▼
본 퀴즈 (9문제)
  ├── 기본 3문제: 핵심 메시지, 주요 개념
  ├── 중급 3문제: 개념 간 관계, 근거 연결
  └── 심화 3문제: 실제 적용, 원리 확장
    │
    ▼
최종 점수 + 후속 선택
```

---

## Block 4: 통합 실습 — 나만의 워크플로우

### 스킬 조합 패턴

| 워크플로우 | 사용 스킬 | 상황 |
|-----------|----------|------|
| 트윗 빠른 번역 | fetch-tweet | 시간 없을 때 요약만 |
| YouTube 깊이 학습 | fetch-youtube → content-digest | 중요한 영상 제대로 소화 |
| 트윗 스레드 학습 | fetch-tweet → content-digest | 긴 스레드 핵심 파악 |
| 비교 분석 | fetch-tweet + fetch-youtube → content-digest | 같은 주제 여러 소스 비교 |

---

## 퀴즈 복습

### Q0. fetch-tweet과 content-digest를 연결해서 쓰는 것을 무엇이라 하나요?
**A**: **스킬 체이닝**. 앞 스킬의 결과를 다음 스킬의 입력으로 연결하는 것. 멀티 에이전트(Day 4)는 여러 에이전트가 동시에 분석하는 패턴이고, 스킬 체이닝은 순차적 파이프라인이다.

### Q1. fetch-tweet 번역 파이프라인이 "요약 → 인사이트 → 전체 번역" 순서인 이유는?
**A**: 전체 번역부터 보면 핵심을 놓치기 쉽기 때문이다. 요약으로 "이 트윗이 뭘 말하는지" 파악하고, 인사이트로 "나에게 어떤 의미인지" 정리한 뒤 전체를 읽으면 맥락 속에서 이해도가 훨씬 높아진다.

### Q2. fetch-youtube에서 'Web Search 보정'이 필요한 이유는?
**A**: YouTube 자동 자막은 AI가 음성을 텍스트로 변환한 것이라 고유명사(Claude → Cloud), 전문 용어(Anthropic → 앤트로피)가 틀릴 수 있다. 영상 메타데이터에서 키워드를 추출해 웹 검색으로 올바른 표기를 확인하고 보정한다.

### Q3. content-digest가 "요약을 먼저 보여주지 않고 퀴즈부터 내는" 이유는?
**A**: Pretesting Effect — 학습 전 테스트가 기억력을 9-12% 향상시킨다. 퀴즈에서 틀리면 Information Gap(궁금함)이 생기고, 이 호기심 상태에서 콘텐츠를 읽으면 기억이 더 잘 남는다.

### Q4-1. 오늘 만든 3개 스킬의 역할은?
**A**: fetch(fetch-tweet, fetch-youtube)는 **가져오기**, content-digest는 **소화하기**. fetch가 번역하는 것이 아니라 원문을 가져와서 번역 파이프라인을 실행하고, digest는 그 결과물로 퀴즈-학습을 수행한다.

### Q4-2. fetch-youtube에만 있고 fetch-tweet에는 없는 단계는?
**A**: **Web Search 보정**. 트윗은 원문 텍스트 그대로라 보정이 불필요하지만, YouTube 자동 자막은 AI 생성이라 고유명사와 전문 용어 오류가 발생할 수 있어 보정이 필수다.

---

## 한 줄 요약

> 외부 콘텐츠를 가져오는(fetch) 스킬과 소화하는(digest) 스킬을 체이닝하면, URL 하나로 요약-인사이트-퀴즈까지 이어지는 완전한 학습 파이프라인이 완성된다.
