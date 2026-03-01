# Block 0: 오리엔테이션

## 캠프 7일 여정 되돌아보기

참가자에게 오늘의 핵심 메시지를 보여준다:

```
Day 1: 혼자 하는 법을 배웠다  → Claude Code 기본기 7가지
Day 2: 도구를 연결했다        → MCP + Context Sync 스킬
Day 3: 모호함을 해결했다      → Clarify vague / unknown / metamedium
Day 4: 돌아봤다               → Session Wrap & Analyze
Day 5: 콘텐츠를 소화했다      → Fetch & Digest
Day 6: 기록했다               → PRD 작성 + GitHub PR 제출
Day 7: 팀을 지휘한다  ← 지금 여기
```

> **오늘부터 당신은 AI 팀장입니다.**
> Claude는 당신의 팀원입니다.

---

## 환경 체크

스킬 시작 시 아래를 자동으로 실행하고 결과를 보여준다:

```bash
git --version
gh auth status
python3 --version
ls .claude/skills/my-*/SKILL.md 2>/dev/null | wc -l
```

출력 형식:

```
=== Day 7 환경 체크 ===
✅ git: 설치됨
✅ GitHub 로그인: 완료 (사용자: {감지된 ID})
✅ Python: 설치됨
✅ 내 스킬: {N}개 발견

준비 완료! 오늘 당신의 스킬 {N}개가 팀원이 됩니다.
```

하나라도 실패하면:

| 실패 항목 | 안내 |
|----------|------|
| git 미설치 | "운영진에게 도움을 요청해주세요." |
| gh 미인증 | "`gh auth login`을 입력하고 GitHub 계정으로 로그인해주세요." |
| Python 미설치 | "운영진에게 도움을 요청해주세요." |
| 스킬 0개 | "Day 2~5 스킬 중 하나라도 먼저 완성해주세요." |

---

## 오늘의 목표

Block 0 완료 후 참가자가 알아야 할 것:

1. **서브에이전트**: Claude 안에서 여러 Claude가 동시에 일한다
2. **팀 오케스트레이션**: TeamCreate로 에이전트 팀을 만들어 지휘한다
3. **PRD 연결**: 내가 만든 스킬들을 에이전트 파이프라인으로 실행한다
4. **공유**: 결과물을 커뮤니티에 공개하고 수료한다

---

## Block 1로 이동

환경 체크 완료 후 AskUserQuestion:

```
question: "환경 체크가 완료되었습니다. Block 1(서브에이전트 체험)으로 넘어갈 준비가 됐나요?"
header: "시작"
options:
  - label: "네, 시작하겠습니다!"
    description: "서브에이전트 개념 설명부터 시작합니다"
  - label: "잠깐, 질문이 있어요"
    description: "질문을 입력해주세요. 답변 후 다시 확인합니다"
```

"잠깐, 질문이 있어요" 선택 시: 질문을 받고 답변한 후 같은 AskUserQuestion을 다시 출력한다.
