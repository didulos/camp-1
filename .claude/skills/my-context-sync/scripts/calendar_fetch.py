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
Google Calendar 일정 수집 스크립트

오늘부터 N일 후까지의 일정을 수집하여 JSON으로 출력한다.

사전 준비:
  gmail_fetch.py와 동일한 credentials.json 사용 가능.
  (Google Cloud Console에서 Calendar API도 추가로 활성화 필요)
  https://console.cloud.google.com/apis/library/calendar-json.googleapis.com

실행:
  uv run python .claude/skills/my-context-sync/scripts/calendar_fetch.py --days 7
"""

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
SCRIPT_DIR = Path(__file__).parent


def get_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    token_path = SCRIPT_DIR / "calendar_token.json"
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
                                "2. Google Calendar API 활성화",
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
            creds = flow.run_local_server(port=8081, open_browser=False)
            print("\n✅ 인증 완료!")

        token_path.write_text(creds.to_json())

    return build("calendar", "v3", credentials=creds)


def fetch_events(days: int = 7) -> dict:
    service = get_service()

    now = datetime.now(timezone.utc)
    time_min = now.isoformat()
    time_max = (now + timedelta(days=days)).isoformat()

    events_result = (
        service.events()
        .list(
            calendarId="primary",
            timeMin=time_min,
            timeMax=time_max,
            singleEvents=True,
            orderBy="startTime",
            maxResults=50,
        )
        .execute()
    )

    raw_events = events_result.get("items", [])
    events = []

    for event in raw_events:
        start = event["start"].get("dateTime", event["start"].get("date", ""))
        end = event["end"].get("dateTime", event["end"].get("date", ""))

        attendees = [
            {
                "email": att.get("email", ""),
                "name": att.get("displayName", ""),
                "status": att.get("responseStatus", ""),
            }
            for att in event.get("attendees", [])
        ]

        description = event.get("description", "") or ""

        events.append(
            {
                "id": event.get("id", ""),
                "title": event.get("summary", "(제목 없음)"),
                "start": start,
                "end": end,
                "location": event.get("location", ""),
                "description": description[:200],
                "attendees": attendees,
                "attendee_count": len(attendees),
                "is_all_day": "date" in event["start"],
            }
        )

    return {
        "source": "Google Calendar",
        "period_days": days,
        "from": now.strftime("%Y-%m-%d"),
        "to": (now + timedelta(days=days)).strftime("%Y-%m-%d"),
        "total": len(events),
        "events": events,
    }


def main():
    parser = argparse.ArgumentParser(description="Google Calendar 일정 수집")
    parser.add_argument("--days", type=int, default=7, help="수집 기간 (일, 기본: 7)")
    args = parser.parse_args()

    result = fetch_events(days=args.days)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
