---
name: my-fetch-tweet
description: X/Twitter URL을 받으면 트윗 원문을 가져와서 요약-인사이트-전체 번역을 제공하는 스킬. "트윗 번역", "트윗 가져와", "X 게시글" 요청에 사용.
---

## API 연동: FxEmbed

X/Twitter는 로그인 없이는 트윗을 읽기 어렵다. FxEmbed(api.fxtwitter.com)를 사용해 인증 없이 트윗 데이터를 JSON으로 가져온다.

### 지원 URL 형식

- `https://x.com/{screen_name}/status/{status_id}`
- `https://twitter.com/{screen_name}/status/{status_id}`
- `https://fxtwitter.com/{screen_name}/status/{status_id}`
- `https://fixupx.com/{screen_name}/status/{status_id}`
- `https://publish.twitter.com/?query=https%3A%2F%2Ftwitter.com%2F{screen_name}%2Fstatus%2F{status_id}&widget=Tweet` (임베드 URL)

### URL 변환 방법

1. 입력된 URL에서 `screen_name`과 `status_id`를 추출한다
2. 도메인을 `api.fxtwitter.com`으로 변환한다

**임베드 URL 처리 (publish.twitter.com):**
- `query=` 파라미터 값을 URL 디코딩한다 (`%3A` → `:`, `%2F` → `/`)
- 디코딩된 URL에서 `screen_name`과 `status_id`를 추출한다

```
입력: https://publish.twitter.com/?query=https%3A%2F%2Ftwitter.com%2Fgarrytan%2Fstatus%2F1234567890&widget=Tweet
디코딩: https://twitter.com/garrytan/status/1234567890
변환: https://api.fxtwitter.com/garrytan/status/1234567890
```

```
입력: https://x.com/garrytan/status/1234567890
변환: https://api.fxtwitter.com/garrytan/status/1234567890
```

### WebFetch로 데이터 가져오기

변환된 URL에 WebFetch를 호출한다. 응답 JSON에서 아래 필드를 추출한다:

| 필드 | 경로 | 설명 |
|------|------|------|
| 트윗 본문 | `tweet.text` | 트윗 원문 텍스트 |
| 작성자 이름 | `tweet.author.name` | 표시 이름 |
| 작성자 ID | `tweet.author.screen_name` | @핸들 |
| 좋아요 수 | `tweet.likes` | 좋아요 카운트 |
| 리트윗 수 | `tweet.retweets` | 리트윗 카운트 |
| 조회수 | `tweet.views` | 조회수 카운트 |
| 인용 트윗 | `tweet.quote` | 인용된 원본 트윗 (있는 경우) |

## 번역 파이프라인

데이터를 가져온 뒤 아래 3단계 순서로 제공한다. **전체 번역을 바로 보여주지 않는다.**

### 1단계 — 요약 (3-5문장)

트윗의 핵심 주장을 한국어로 요약한다.

- 작성자 이름(@핸들)과 인게이지먼트 수치(좋아요 / 리트윗 / 조회수)를 첫 줄에 포함한다
- 트윗이 스레드라면 전체 흐름을 3-5문장으로 압축한다

**인게이지먼트 수치 포맷 규칙:**
- 1,000 미만: 숫자 그대로 (예: 333)
- 1,000 이상: K 단위 소수점 1자리 (예: 12,300 → 12.3K)
- 1,000,000 이상: M 단위 소수점 1자리 (예: 1,200,000 → 1.2M)

예시 출력:
```
@garrytan (좋아요 12.3K / 리트윗 2.1K / 조회수 890K)

이 트윗은 AI 에이전트 시대에 개발자의 역할 변화를 다룬다.
단순 코딩보다 시스템 설계와 에이전트 지휘 능력이 핵심이 된다고 주장한다.
앞으로 10배 생산성 향상이 가능하지만, 그만큼 책임도 커진다고 강조한다.
```

### 2단계 — 인사이트 (3개)

트윗의 의미를 3가지 관점으로 분석한다.

1. **핵심 메시지**: 이 트윗이 정말 말하고 싶은 것 (저자의 핵심 주장)
2. **시사점**: 업계/트렌드에서의 의미 (왜 지금 이 말이 중요한가)
3. **적용점**: 나(독자)에게 어떤 의미인지 (내 상황에서 어떻게 활용할 수 있는가)

### 3단계 — 전체 번역

원문 전체를 자연스러운 한국어로 번역한다.

- 인용 트윗(`tweet.quote`)이 있으면 함께 번역하고 인용임을 표시한다
- 전문 용어는 원문을 병기한다 (예: "에이전트(Agent)", "컨텍스트 윈도우(Context Window)")
- 원문의 뉘앙스와 어조를 최대한 살린다
- 번역 후 원문 URL을 출처로 표기한다

### 4단계 — content-digest 연결 (선택)

번역 파이프라인 완료 후, 사용자가 원하면 my-content-digest 스킬로 이어서 학습할 수 있음을 안내한다:

```
💡 이 콘텐츠로 퀴즈-학습을 하려면 "이 트윗으로 퀴즈 내줘"라고 입력하세요.
   → my-content-digest 스킬(Quiz-First 방식)이 자동으로 활성화됩니다.
```

### 스레드 처리

트윗이 스레드(연속 게시글)인 경우 추가 수집이 필요하다.

**스레드 감지 방법:**
- 트윗 본문에 "🧵", "(1/N)", "1/" 등의 패턴이 있으면 스레드로 판단한다
- 트윗 본문 마지막이 "..."이나 미완성 문장으로 끝나면 스레드일 수 있다

**스레드 전체 수집 방법:**
1. 첫 번째 트윗 URL로 데이터를 가져온다
2. `tweet.replies` 또는 같은 `screen_name`의 연속 트윗을 확인한다
3. FxEmbed는 스레드를 자동 수집하지 않으므로, 사용자에게 아래 안내를 제공한다:

```
이 트윗은 스레드입니다. 전체 스레드를 보려면:
1. 원본 X/Twitter 링크에서 스레드의 마지막 트윗 URL을 복사해주세요.
2. 각 트윗 URL을 순서대로 제공해주시면 전체를 번역하겠습니다.
```

**1단계 요약 시 스레드 처리:**
- "스레드 (N개 트윗)" 표시를 첫 줄에 추가한다
- 수집된 트윗들의 전체 흐름을 3-5문장으로 압축한다

## WebFetch Fallback

스크립트 실행이 어렵거나 API 호출이 실패한 경우, WebFetch로 직접 API를 호출한다.

### 사용 방법

1. 입력 URL에서 `screen_name`과 `status_id`를 추출한다
2. 아래 형식으로 WebFetch를 호출한다:

```
URL: https://api.fxtwitter.com/{screen_name}/status/{status_id}
Prompt: "Extract the full tweet text, author name, and engagement metrics"
```

### 예시

```
URL: https://api.fxtwitter.com/garrytan/status/1234567890
Prompt: "Extract the full tweet text, author name, and engagement metrics"
```

WebFetch 결과에서 트윗 본문, 작성자, 인게이지먼트 수치를 추출한 뒤 동일한 번역 파이프라인(요약 → 인사이트 → 전체 번역)을 적용한다.

### Fallback 적용 순서

1. 기본: FxEmbed API URL 변환 후 WebFetch 호출
2. 실패 시: WebFetch Fallback으로 재시도
3. 재시도도 실패 시: "트윗을 가져올 수 없습니다. URL을 확인해주세요" 안내
