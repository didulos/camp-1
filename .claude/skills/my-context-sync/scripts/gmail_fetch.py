#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "google-auth",
#   "google-auth-oauthlib",
#   "google-auth-httplib2",
#   "google-api-python-client",
# ]
# ///
"""
Gmail 이메일 수집 스크립트

최근 N일간의 이메일을 수집하여 JSON으로 출력한다.

사전 준비:
  1. Google Cloud Console에서 프로젝트 생성
     https://console.cloud.google.com/
  2. Gmail API 활성화
     https://console.cloud.google.com/apis/library/gmail.googleapis.com
  3. OAuth 2.0 사용자 인증 정보 생성 → credentials.json 다운로드
     https://console.cloud.google.com/apis/credentials
  4. credentials.json을 이 스크립트와 같은 폴더에 저장
     경로: .claude/skills/my-context-sync/scripts/credentials.json
  5. 최초 실행 시 브라우저에서 Google 로그인 → 허용 클릭

실행:
  uv run python .claude/skills/my-context-sync/scripts/gmail_fetch.py --days 7
"""

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]
SCRIPT_DIR = Path(__file__).parent


def get_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    token_path = SCRIPT_DIR / "gmail_token.json"
    creds_path = SCRIPT_DIR / "credentials.json"

    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not creds_path.exists():
                print(
                    json.dumps(
                        {
                            "error": "credentials.json 파일이 없습니다.",
                            "guide": [
                                "1. https://console.cloud.google.com/ 접속",
                                "2. Gmail API 활성화",
                                "3. OAuth 2.0 인증 정보 생성 → credentials.json 다운로드",
                                "4. .claude/skills/my-context-sync/scripts/credentials.json 에 저장",
                            ],
                        },
                        ensure_ascii=False,
                        indent=2,
                    )
                )
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(str(creds_path), SCOPES)
            print("\n🔐 Google 인증이 필요합니다.")
            print("아래 URL을 Windows 브라우저에 복사해서 열어주세요:\n")
            creds = flow.run_local_server(port=8080, open_browser=False)
            print("\n✅ 인증 완료!")

        token_path.write_text(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def fetch_emails(days: int = 7) -> dict:
    service = get_service()

    after_date = (datetime.now() - timedelta(days=days)).strftime("%Y/%m/%d")
    query = f"after:{after_date}"

    results = (
        service.users()
        .messages()
        .list(userId="me", q=query, maxResults=50)
        .execute()
    )
    messages = results.get("messages", [])

    emails = []
    unread_count = 0

    for msg in messages:
        msg_detail = (
            service.users()
            .messages()
            .get(
                userId="me",
                id=msg["id"],
                format="metadata",
                metadataHeaders=["Subject", "From", "Date"],
            )
            .execute()
        )

        headers = {
            h["name"]: h["value"]
            for h in msg_detail["payload"]["headers"]
        }
        labels = msg_detail.get("labelIds", [])
        is_unread = "UNREAD" in labels
        needs_reply = "IMPORTANT" in labels and is_unread

        if is_unread:
            unread_count += 1

        emails.append(
            {
                "id": msg["id"],
                "subject": headers.get("Subject", "(제목 없음)"),
                "from": headers.get("From", ""),
                "date": headers.get("Date", ""),
                "is_unread": is_unread,
                "needs_reply": needs_reply,
                "labels": labels,
            }
        )

    return {
        "source": "Gmail",
        "period_days": days,
        "total": len(emails),
        "unread": unread_count,
        "emails": emails,
    }


def main():
    parser = argparse.ArgumentParser(description="Gmail 이메일 수집")
    parser.add_argument("--days", type=int, default=7, help="수집 기간 (일, 기본: 7)")
    args = parser.parse_args()

    result = fetch_emails(days=args.days)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
