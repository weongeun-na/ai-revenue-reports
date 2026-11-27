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
| `sync_report.py` | 매일 갱신용: `downloads/해외_AI_수익화_리포트.html`의 데이터와 `downloads/build/template.html`의 화면(스타일·스크립트)을 이 페이지로 옮겨 줌 |

## 새 회차 추가 방법 (매일 07:30 자동 작업용)

1. `downloads/해외_AI_수익화_리포트.html`의 REPORT_DATA 맨 앞에 새 회차를 추가합니다.
2. 아래 둘을 실행합니다. `sync_report.py`가 `<head>`(타이틀·홈 화면 메타태그·파비콘·manifest)는 그대로 두고, 본문·스타일·스크립트는 `downloads/build/template.html` 최신 판으로 다시 만들며 데이터와 `1~NN회차` 표기까지 맞춰 줍니다. (예전처럼 데이터만 갈아 끼우지 않으므로, 화면에 새 블록을 더해도 그대로 올라갑니다.)
   ```bash
   python3 /workspace/ai-revenue-reports/sync_report.py
   cd /workspace/ai-revenue-reports && git add -A && git commit -m "12회차 추가" && git push origin main
   ```
3. 1~2분 뒤 https://weongeun-na.github.io/ai-revenue-reports/ 가 새 회차로 열리는지 확인합니다.

## 자료를 다시 만들 때

`downloads/build/build_report.py`가 `report_data.json`과 `deep_apply.json`(회차별 실전 적용 카드)을 합쳐 `downloads/해외_AI_수익화_리포트.html`·`.md`를 다시 만듭니다.

```bash
python3 /workspace/downloads/build/build_report.py
python3 /workspace/ai-revenue-reports/sync_report.py
```
