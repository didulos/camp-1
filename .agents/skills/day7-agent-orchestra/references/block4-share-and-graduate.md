# Block 4: 3분 시연 공유 + 수료 선언

## 목표

"내가 만든 AI 팀이 일하는 모습"을 세상에 공개하고, 7일 캠프를 공식 수료한다.

---

## Step 1: 한 줄 후기 작성

AskUserQuestion:

```
question: "7일 캠프를 한 줄로 표현한다면?"
header: "한 줄 후기"
options:
  - label: "AI를 쓰는 사람에서 AI를 지휘하는 사람이 됐다"
    description: ""
  - label: "스킬이라는 개념 자체가 나에게 새로운 관점이었다"
    description: ""
  - label: "막막했던 자동화가 이제 손에 잡히는 느낌이다"
    description: ""
  - label: "직접 입력하기"
    description: "나만의 한 줄 후기를 작성합니다"
```

---

## Step 2: 공유 방법 선택

AskUserQuestion:

```
question: "에이전트 실행 결과와 후기를 어디에 공유할까요?"
header: "공유 방법"
options:
  - label: "Slack 캠프 채널에 공유"
    description: "결과를 복사해서 캠프 Slack 채널에 직접 붙여넣기"
  - label: "GitHub Discussion에 포스팅"
    description: "gh 명령어로 자동 생성합니다"
  - label: "둘 다"
    description: "Slack과 GitHub Discussion 모두에 공유합니다"
  - label: "지금은 건너뛰기"
    description: "공유 없이 수료 선언으로 넘어갑니다"
```

### Slack 공유 (선택 시)

아래 형식으로 Slack에 붙여넣을 메시지를 출력한다:

```
=== Day 7 완료 공유 ===

[복사해서 Slack에 붙여넣기]

🤖 AI Native Camp 7일차 완료!

GitHub: {github-id}
만든 에이전트 팀: {my-team-X}
처리한 콘텐츠: {제목}
퀴즈 점수: {n}/12

한 줄 후기: "{선택한 후기}"

#ai-native-camp #day7
```

### GitHub Discussion 자동 생성 (선택 시)

```bash
gh api repos/didulos/camp-1/discussions \
  --method POST \
  --field title="[Day 7 완료] {github-id}의 에이전트 팀 시연" \
  --field body="## Day 7 완료 보고

**GitHub ID**: {github-id}
**에이전트 팀**: {my-team-X}
**처리한 콘텐츠**: {제목}
**퀴즈 점수**: {n}/12

## 한 줄 후기
> {선택한 후기}

## 만든 스킬 목록
{7일간 생성한 my- 스킬 목록}"
```

---

## Step 3: 수료 선언

공유 완료 후 수료 메시지를 출력한다:

```
╔══════════════════════════════════════════════╗
║                                              ║
║      AI Native Camp 1기 수료 완료           ║
║                                              ║
║   {github-id} 님,                           ║
║   7일간 함께해주셔서 감사합니다.             ║
║                                              ║
║   7일간 당신이 만든 것들:                   ║
║   ✅ Context Sync 스킬                      ║
║   ✅ Clarify 스킬 (vague/unknown/meta)      ║
║   ✅ Session Wrap 스킬                      ║
║   ✅ Fetch & Digest 스킬                    ║
║   ✅ PRD 문서 (GitHub PR #{PR번호})         ║
║   ✅ 에이전트 팀 스킬 ({my-team-X})        ║
║                                              ║
║   이제 당신은 AI Native입니다.              ║
║                                              ║
╚══════════════════════════════════════════════╝
```

---

## 다음 30일 도전 과제

수료 후 참가자에게 제시하는 자립 과제:

| 주차 | 도전 과제 |
|------|----------|
| **1주차** | 만든 스킬 3개를 실제 업무에 각 1회 이상 사용해보기 |
| **2주차** | 새로운 스킬 1개를 직접 설계하고 제작하기 |
| **3주차** | 팀원 또는 동료 1명에게 Claude Code 소개하기 |
| **4주차** | 에이전트 팀으로 반복 업무 1개를 완전 자동화하기 |

> **기억하세요**: 스킬은 한 번 만들면 계속 씁니다.
> 오늘 만든 에이전트 팀이 내일부터 당신 대신 일합니다.
