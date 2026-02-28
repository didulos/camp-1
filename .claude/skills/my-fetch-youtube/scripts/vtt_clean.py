#!/usr/bin/env python3
"""
vtt_clean.py — YouTube VTT 자막 파일 정제 스크립트

용도: yt-dlp로 추출한 VTT 파일에서 타임스탬프, HTML 태그, 번호, 인접 중복을 제거하고
     순수 텍스트를 반환한다.

사용법:
    python3 vtt_clean.py              # /tmp/*.vtt glob 자동 탐색
    python3 vtt_clean.py /tmp/abc.vtt  # 특정 파일 지정

언어 우선순위: .ko. > .en. (한국어 우선)
"""

import re
import glob
import os
import sys


def find_vtt_file(path_arg=None):
    """VTT 파일 탐색: 인자 지정 시 해당 경로, 없으면 /tmp/*.vtt glob + 수정시간 정렬"""
    if path_arg:
        return path_arg

    vtt_files = sorted(glob.glob('/tmp/*.vtt'), key=os.path.getmtime, reverse=True)
    vtt_file = next((f for f in vtt_files if '.ko.' in f), None) \
            or next((f for f in vtt_files if '.en.' in f), None)

    return vtt_file


def clean_vtt(file_path):
    """VTT 파일을 읽어 순수 텍스트로 정제한다"""
    with open(file_path, 'r', encoding='utf-8') as f:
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

    return ' '.join(clean_lines)


def main():
    path_arg = sys.argv[1] if len(sys.argv) > 1 else None
    vtt_file = find_vtt_file(path_arg)

    if not vtt_file:
        print("자막 파일을 찾을 수 없습니다. yt-dlp로 자막을 먼저 추출하세요.")
        sys.exit(1)

    result = clean_vtt(vtt_file)
    print(result)


if __name__ == '__main__':
    main()
