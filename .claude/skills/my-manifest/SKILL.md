---
name: my-manifest
description: camp-1 전체 진행 현황을 스캔해 MANIFEST.md를 생성한다. 스킬 설치 상태, 리뷰 완성도, sync 기록, 기타 문서를 한 파일로 정리한다. "/manifest", "현황 확인", "진행 상황", "MANIFEST" 요청에 사용.
---

# my-manifest

camp-1 프로젝트의 전체 진행 현황을 자동으로 스캔하여 `MANIFEST.md`를 생성합니다.

## 실행

아래 명령어를 실행하세요:

```bash
python3 .claude/skills/my-manifest/scripts/generate_manifest.py
```

## 생성 항목

| 섹션 | 내용 |
|------|------|
| 커리큘럼 스킬 (Day 1-7) | 스킬 설치 여부 + 리뷰 파일 완성도 |
| 나만의 스킬 (My Skills) | my-* 스킬 목록 |
| Context Sync 기록 | sync/ 디렉토리의 날짜별 파일 |
| 기타 문서 | requirements/ 의 비리뷰 파일 |

## 옵션

```bash
# stdout으로만 출력 (파일 저장 없음)
python3 .claude/skills/my-manifest/scripts/generate_manifest.py --print

# 다른 경로에 저장
python3 .claude/skills/my-manifest/scripts/generate_manifest.py --output docs/STATUS.md
```

## 실행 후

생성된 `MANIFEST.md`를 사용자에게 보여주고, 리뷰가 없는 Day를 확인하여 `/my-review-day` 실행을 제안하세요.
