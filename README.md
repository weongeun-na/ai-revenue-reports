# AI 수익화 리포트

해외 AI 수익화 사례를 매일 아침 한 페이지로 정리한 리포트입니다.
매일 07:30 정기 작업이 새 회차를 추가해 자동으로 갱신합니다.

- 주소: https://weongeun-na.github.io/ai-revenue-reports/
- 기기 홈 화면에 추가하면 앱처럼 바로 열립니다. (크롬·삼성 인터넷 → 메뉴 → 홈 화면에 추가)

## 파일

| 파일 | 설명 |
| --- | --- |
| `index.html` | 리포트 전체 (스타일·스크립트·데이터가 한 파일에 들어 있음) |
| `manifest.json` | 홈 화면 아이콘·이름 설정 |
| `icon.svg`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` | 아이콘 |
| `.nojekyll` | GitHub Pages가 Jekyll 없이 파일을 그대로 올리도록 함 |

## 새 회차 추가 방법 (매일 07:30 자동 작업용)

1. `downloads/해외_AI_수익화_리포트.html`에 REPORT_DATA 맨 앞에 새 회차를 추가합니다.
2. 이 폴더의 `index.html`도 같은 내용으로 갱신합니다.
   ```bash
   cp /workspace/downloads/해외_AI_수익화_리포트.html /tmp/new.html   # 또는 편집한 파일
   ```
   `index.html`의 `<head>`에는 홈 화면용 메타태그·파비콘·manifest 링크가 들어 있으므로,
   원본 파일을 통째로 덮어쓰지 말고 **`<script id="report-data" type="application/json">` 안의 데이터 부분만** 교체합니다.
3. 커밋하고 푸시하면 1~2분 안에 사이트에 반영됩니다.
   ```bash
   cd /workspace/ai-revenue-reports
   git add index.html && git commit -m "12회차 추가" && git push origin main
   ```
