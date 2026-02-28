---
name: my-fetch-youtube
description: YouTube URL을 받으면 자막을 추출하고, Web Search로 자동자막 오류를 보정한 뒤, 요약-인사이트-전체 번역을 제공하는 스킬. "유튜브 번역", "영상 정리", "YouTube 요약" 요청에 사용.
---

## 자막 추출

YouTube 자막은 yt-dlp로 추출한다. **영상은 다운로드하지 않고 자막 파일만 가져온다.**

### yt-dlp 자막 추출 명령어

임시 파일은 `/tmp`에 저장하고, 파일명 충돌 방지를 위해 영상 ID를 포함한다:

```bash
yt-dlp --write-auto-sub --sub-lang "ko,en" --skip-download \
  --convert-subs vtt -o "/tmp/%(id)s" "{URL}"
```

### 오류 처리 Fallback

일부 자막(특히 영어 자동 자막)은 HTTP 429(Too Many Requests) 오류가 발생할 수 있다.

```
처리 원칙:
- 한국어 자막 추출 성공 → 영어 자막 오류는 무시하고 한국어로 진행
- 한국어 자막도 실패 → 영어 자막으로 재시도
- 둘 다 실패 → "이 영상에는 자막이 없습니다" 안내
```

오류 발생 시 yt-dlp 출력에서 `ERROR: Unable to download` 메시지를 확인하되, **다른 언어 자막이 이미 성공했다면 경고 무시하고 계속 진행한다.**

| 옵션 | 설명 |
|------|------|
| `--write-auto-sub` | 자동 생성 자막 포함 |
| `--sub-lang "ko,en"` | 한국어 우선, 영어 차선 |
| `--skip-download` | 영상 파일 다운로드 안 함 |
| `--convert-subs vtt` | VTT 형식으로 변환 |
| `-o "%(title)s"` | 영상 제목을 파일명으로 사용 |

### VTT → 순수 텍스트 정제

추출된 VTT 파일에는 타임스탬프·번호·HTML 태그·중복 라인이 섞여 있다. Python 스크립트로 처리한다:

```python
python3 - <<'EOF'
import re, glob, os

# yt-dlp가 /tmp/{id}.ko.vtt 또는 /tmp/{id}.en.vtt 형태로 생성한 파일을 찾는다
# 수정시간 내림차순 정렬 → 가장 최근 파일 우선 선택
vtt_files = sorted(glob.glob('/tmp/*.vtt'), key=os.path.getmtime, reverse=True)

# 한국어 우선, 영어 차선
vtt_file = next((f for f in vtt_files if '.ko.' in f), None) \
        or next((f for f in vtt_files if '.en.' in f), None)

if not vtt_file:
    print("자막 파일을 찾을 수 없습니다.")
    exit(1)

with open(vtt_file, 'r') as f:
    content = f.read()

lines = content.split('\n')
clean_lines = []
prev = ''
for line in lines:
    line = re.sub(r'\d{2}:\d{2}:\d{2}[^\n]*', '', line)  # 타임스탬프 제거
    line = re.sub(r'<[^>]+>', '', line)                   # HTML 태그 및 < 잔여 문자 제거
    line = re.sub(r'^\d+$', '', line)                     # 자막 번호 제거
    line = line.strip()
    if not line or line in ('WEBVTT', 'Kind: captions', 'Language: ko', 'Language: en'):
        continue
    if line != prev:          # 인접 중복 라인 제거
        clean_lines.append(line)
        prev = line

print(' '.join(clean_lines))
EOF
```

각 단계의 역할:
1. 타임스탬프 제거 (`00:00:00.000 --> 00:00:02.000` 형식)
2. HTML 태그 및 `<` 잔여 문자 제거 (`<c>`, `<00:00>` 등)
3. 자막 번호(숫자만 있는 줄) 제거
4. WEBVTT 헤더·메타데이터 줄 제거
5. **인접 중복 라인 제거** — VTT 특성상 같은 문장이 여러 번 등장하는 문제 해결

> sed 대신 Python을 사용하는 이유: sed는 줄 단위 처리라 이전 줄과의 비교(중복 제거)가 어렵다. Python은 `prev` 변수로 인접 중복을 정확히 제거한다.

### 자막 언어 우선순위

자막을 선택할 때 아래 순서로 시도한다:

```
1순위: 한국어 수동 자막 (*.ko.vtt)
2순위: 영어 수동 자막 (*.en.vtt)
3순위: 한국어 자동 자막 (*.ko.vtt — auto-generated)
4순위: 영어 자동 자막 (*.en.vtt — auto-generated)
```

> 수동 자막이 정확도가 가장 높다. 자동 자막은 고유명사·전문 용어가 틀릴 수 있어 Web Search 보정이 필요하다.

### 자막 없는 경우

자막 파일이 생성되지 않으면:

```
이 영상에는 자막이 없습니다. 다른 영상을 선택해주세요.
```

## 메타데이터 추출

자막 추출과 함께 영상의 메타데이터도 가져온다. 메타데이터는 Web Search 보정의 재료가 된다.

### 명령어

```bash
yt-dlp --dump-json --no-download "{URL}"
```

JSON 응답에서 아래 필드를 추출한다:

| 필드 | JSON 키 | 설명 |
|------|---------|------|
| 영상 제목 | `title` | Web Search 보정의 핵심 키워드 소스 |
| 영상 설명 | `description` | 고유명사·전문 용어 확인에 활용 |
| 채널명 | `channel` | 발화자 컨텍스트 파악 |
| 재생 시간 | `duration` | 초 단위 (10분 = 600) |
| 챕터 목록 | `chapters` | 챕터별 구분 번역에 활용 (있는 경우) |

### 활용 방법

```
1. title + description에서 고유명사·전문 용어 키워드 추출
2. 추출한 키워드를 Web Search 보정(Step 4)에 전달
3. duration이 600초(10분) 이상이면 Task Agent 처리 안내
4. chapters가 있으면 번역 시 챕터별로 구분
```

### 언어 감지 및 출력 분기

메타데이터의 `language` 또는 자막 파일명(`*.ko.vtt` / `*.en.vtt`)으로 영상 언어를 판단한다:

| 영상 언어 | 자막 상태 | 출력 방식 |
|----------|----------|----------|
| 영어 | 한국어 자막 없음 → 영어 자막 사용 | 요약·인사이트·**전체 번역** |
| 한국어 | 한국어 자막 사용 | 요약·인사이트·**전체 내용 정리** (번역 불필요) |
| 기타 언어 | 자동 자막 사용 | 요약·인사이트·**전체 번역** |

> 한국어 영상은 이미 한국어이므로 "번역" 대신 "챕터별 내용 정리" 형태로 제공한다.

### 예시 출력

```json
{
  "title": "Anthropic CEO Dario Amodei on Claude 3.5 and AI Safety",
  "channel": "Lex Fridman",
  "duration": 7234,
  "description": "Dario Amodei is the CEO of Anthropic...",
  "chapters": [
    {"title": "Introduction", "start_time": 0},
    {"title": "Claude 3.5 Sonnet", "start_time": 542}
  ]
}
```

→ 키워드 추출: `Anthropic`, `Dario Amodei`, `Claude 3.5`, `Lex Fridman`, `AI Safety`

## Web Search 보정

자동 자막의 오류를 웹 검색으로 교정한다. **이 단계가 fetch-youtube의 품질을 결정한다.**

### Step 1: 키워드 추출 (5-10개)

메타데이터(title + description)에서 아래 3가지 유형의 키워드를 추출한다:

- **고유명사**: 사람 이름, 회사명, 제품명 (예: `Dario Amodei`, `Anthropic`, `Claude 3.5`)
- **전문 용어**: 업계 용어, 기술 용어 (예: `Constitutional AI`, `RLHF`, `context window`)
- **약어**: 대문자 약어 (예: `AGI`, `LLM`, `MCP`, `API`)

### Step 2: WebSearch 병렬 실행

추출한 키워드별로 WebSearch를 병렬로 실행한다:

```
검색 쿼리 유형:
- "{키워드} 정확한 표기"          → 한국어 표기 확인
- "{사람 이름} {회사명}"          → 인물 정보 확인
- "{전문 용어} explained"         → 용어 정의 확인
```

병렬 실행 예시:
```
WebSearch("Anthropic 정확한 표기")
WebSearch("Dario Amodei Anthropic")
WebSearch("Constitutional AI explained")
WebSearch("RLHF machine learning explained")
```

### Step 3: 자막 오류 보정

검색 결과를 바탕으로 자동 자막의 오류를 수정하고, 보정 내역을 기록한다:

| 원문 (자동 자막) | 수정 후 | 보정 근거 |
|----------------|---------|---------|
| Cloud | Claude | Anthropic 공식 AI 모델명 |
| 앤트로피 | Anthropic | 회사 공식 한글 표기 없음, 영문 유지 |
| Constitutional AI | Constitutional AI | 올바른 표기 확인 |
| 알에프에이치에프 | RLHF | 약어 원문 병기 |

### 보정 전/후 예시

**보정 전** (자동 자막 원문):
```
오늘은 앤트로피의 CEO 다리오 아모데이가 클라우드 3.5와 알에이치엘에프에 대해 이야기합니다.
앤트로피는 헌법적 에이아이 방식으로 모델을 훈련합니다.
```

**보정 후**:
```
오늘은 Anthropic의 CEO Dario Amodei가 Claude 3.5와 RLHF(Reinforcement Learning from Human Feedback)에 대해 이야기합니다.
Anthropic은 Constitutional AI 방식으로 모델을 훈련합니다.
```

> 보정된 자막을 번역 파이프라인(Step 5)에 전달한다.

## 번역 파이프라인

Web Search로 보정된 자막을 받아 3단계 순서로 제공한다. **전체 번역을 바로 보여주지 않는다.**

### 긴 영상 처리 안내

`duration`이 600초(10분) 이상인 경우:

```
이 영상은 [N]분 분량입니다. 긴 영상이라 Task Agent로 처리합니다.
처리 시간이 다소 걸릴 수 있습니다.
```

Task Agent를 사용해 자막 전체를 컨텍스트 초과 없이 처리한다.

---

### 1단계 — 요약 (3-5문장)

영상의 핵심 내용을 한국어로 압축한다.

- 채널명, 영상 제목, 재생 시간을 첫 줄에 포함한다
- 영상의 핵심 주제를 3-5문장으로 요약한다
- 챕터가 있으면 각 챕터의 핵심을 한 문장씩 포함한다

예시 출력:
```
[Lex Fridman] "Dario Amodei: Anthropic CEO on Claude..." (2시간 1분)

이 인터뷰에서 Dario Amodei는 Claude 3.5의 개발 철학과 AI 안전성을 다룬다.
Constitutional AI가 어떻게 모델의 가치 정렬을 돕는지 설명한다.
AGI 도달 시점과 Anthropic의 장기 전략도 솔직하게 공유한다.
```

### 2단계 — 인사이트 (3개)

영상의 의미를 3가지 관점으로 분석한다.

1. **핵심 메시지**: 이 영상이 정말 말하고 싶은 것 (발화자의 핵심 주장)
2. **시사점**: 업계/트렌드에서의 의미 (왜 지금 이 내용이 중요한가)
3. **적용점**: 나(시청자)에게 어떤 의미인지 (내 상황에서 어떻게 활용할 수 있는가)

### 3단계 — 전체 번역된 아티클

보정된 자막 전체를 읽기 쉬운 아티클 형태로 번역한다.

- **챕터가 있으면** 챕터별로 소제목을 붙여 구분한다
- **보정된 용어를 사용**한다 (Web Search 보정 결과 적용)
- **전문 용어는 원문을 병기**한다 (예: "강화학습(RLHF)", "컨텍스트 윈도우(Context Window)")
- 원문의 뉘앙스와 어조를 최대한 살린다
- 마지막에 원본 YouTube URL을 출처로 표기한다

### 4단계 — content-digest 연결 (선택)

번역/정리 완료 후, 사용자가 원하면 my-content-digest 스킬로 이어서 학습할 수 있음을 안내한다:

```
💡 이 영상으로 퀴즈-학습을 하려면 "이 영상으로 퀴즈 내줘"라고 입력하세요.
   → my-content-digest 스킬(Quiz-First 방식)이 자동으로 활성화됩니다.
```
