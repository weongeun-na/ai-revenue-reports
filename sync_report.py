#!/usr/bin/env python3
"""downloads/해외_AI_수익화_리포트.html 의 데이터와 화면(template.html)을 이 폴더의 index.html 에 반영한다.

- index.html 의 <head>(타이틀·홈 화면 메타태그·파비콘·manifest 링크)는 그대로 두고,
  본문·스타일·스크립트는 downloads/build/template.html 의 최신 판으로 다시 만든다.
  (예전에는 데이터만 갈아 끼워서, 화면에 새 블록을 더해도 GitHub Pages 에는 안 나왔다.)
- <script id="report-data"> 안의 JSON 은 리포트 HTML 의 값을 그대로 옮긴다.
- 제목의 "1~NN회차" 표기도 데이터의 회차 범위에 맞춰 자동으로 고친다.

사용법:  python3 sync_report.py
"""
import json
import pathlib
import re
import sys

SRC = pathlib.Path("/workspace/downloads/해외_AI_수익화_리포트.html")
TEMPLATE = pathlib.Path("/workspace/downloads/build/template.html")
DST = pathlib.Path(__file__).resolve().parent / "index.html"
PAT = re.compile(r'(<script id="report-data" type="application/json">)(.*?)(</script>)', re.S)
HEAD = re.compile(r"^.*?</head>", re.S)
STYLE = re.compile(r"<style>.*?</style>", re.S)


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

    page = DST.read_text(encoding="utf-8")
    hm = HEAD.search(page)
    if not hm:
        sys.exit("[!] index.html 의 <head> 를 찾지 못했습니다.")
    head = hm.group(0)

    tpl = TEMPLATE.read_text(encoding="utf-8")
    if "__REPORT_DATA__" not in tpl:
        sys.exit("[!] template.html 에 __REPORT_DATA__ 자리가 없습니다.")
    # 화면 모양(스타일)은 템플릿 것을 쓰고, 제목·홈화면 메타·아이콘만 index 것을 남긴다.
    tpl_style = STYLE.search(tpl)
    if not tpl_style:
        sys.exit("[!] template.html 에 <style> 블록이 없습니다.")
    if not STYLE.search(head):
        sys.exit("[!] index.html 의 <head> 안에 <style> 블록이 없습니다.")
    head = STYLE.sub(lambda m: tpl_style.group(0), head, count=1)
    body = tpl.split("</head>", 1)[1]
    new_page = head + body
    new_page = PAT.sub(lambda m: m.group(1) + "\n" + raw + "\n" + m.group(3), new_page, count=1)

    # 제목·안내 문구의 회차 범위 갱신 (예: 1~11회차 -> 1~12회차)
    new_page = re.sub(r"1~\d+회차", f"1~{hi}회차", new_page)

    if new_page == page:
        print(f"[=] 변경 없음 (회차 {lo}~{hi}, {len(rounds)}개)")
        return

    DST.write_text(new_page, encoding="utf-8")
    print(f"[+] index.html 갱신 완료 — 회차 {lo}~{hi}, {len(rounds)}개, 데이터 {len(raw)}자")


if __name__ == "__main__":
    main()
