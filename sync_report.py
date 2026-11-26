#!/usr/bin/env python3
"""downloads/해외_AI_수익화_리포트.html 의 REPORT_DATA 를 이 폴더의 index.html 에 반영한다.

- index.html 의 <head>(타이틀·홈 화면 메타태그·파비콘·manifest 링크)는 건드리지 않고
  <script id="report-data"> 안의 JSON 만 교체한다.
- 제목의 "1~NN회차" 표기도 데이터의 회차 범위에 맞춰 자동으로 고친다.

사용법:  python3 sync_report.py
"""
import json
import pathlib
import re
import sys

SRC = pathlib.Path("/workspace/downloads/해외_AI_수익화_리포트.html")
DST = pathlib.Path(__file__).resolve().parent / "index.html"
PAT = re.compile(r'(<script id="report-data" type="application/json">)(.*?)(</script>)', re.S)


def read_data(path):
    text = path.read_text(encoding="utf-8")
    m = PAT.search(text)
    if not m:
        sys.exit(f"[!] report-data 블록을 찾지 못했습니다: {path}")
    raw = m.group(2).strip()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        sys.exit(f"[!] 데이터 JSON 해석 실패({path}): {e}")
    return text, m, raw, data


def main():
    _, _, raw, data = read_data(SRC)
    rounds = [int(d.get("round", 0)) for d in data if isinstance(d, dict)]
    if not rounds:
        sys.exit("[!] 데이터에 회차가 없습니다.")
    lo, hi = min(rounds), max(rounds)

    page, m, _, _ = read_data(DST)
    new_page = page[: m.start(2)] + "\n" + raw + "\n" + page[m.end(2):]

    # 제목의 회차 범위 표기 갱신 (예: 1~11회차 -> 1~12회차)
    new_page = re.sub(r"1~\d+회차", f"1~{hi}회차", new_page)

    if new_page == page:
        print(f"[=] 변경 없음 (회차 {lo}~{hi}, {len(rounds)}개)")
        return

    DST.write_text(new_page, encoding="utf-8")
    print(f"[+] index.html 갱신 완료 — 회차 {lo}~{hi}, {len(rounds)}개, 데이터 {len(raw)}자")


if __name__ == "__main__":
    main()
