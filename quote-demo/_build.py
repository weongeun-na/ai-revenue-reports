# -*- coding: utf-8 -*-
"""견적 실장 맞춤 데모 4종 + 인덱스 생성기 (2026-11-29)
단가 출처: 각 업체가 공개한 단가(당근 프로필·블로그). 데모 표기·개인정보 동의·무전송 안전장치 포함.
"""
import os, json, pathlib

def won(n):
    return f"{int(n):,}"

OUT = pathlib.Path(__file__).parent

# ---------------------------------------------------------------- 공통 CSS
BASE_CSS = r"""
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:#E7EDF4;color:#111C2A;font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;font-size:15px;line-height:1.55;-webkit-font-smoothing:antialiased;word-break:keep-all}
h1,h2,h3,p,ul,dl,dd,dt,table{margin:0}
button{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
a{color:inherit;text-decoration:none;-webkit-tap-highlight-color:transparent}
[hidden]{display:none!important}
.shell{max-width:560px;margin:0 auto;background:var(--bg);min-height:100dvh;box-shadow:0 0 60px rgba(12,30,50,.12)}
/* 상단 바 */
.top{position:sticky;top:0;z-index:40;background:var(--deep);color:#fff;padding:calc(10px + env(safe-area-inset-top)) 16px 10px}
.top .row{display:flex;align-items:center;gap:10px}
.mark{width:36px;height:36px;border-radius:11px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.2);display:grid;place-items:center;font-weight:800;font-size:15px;letter-spacing:-.02em}
.who{min-width:0;flex:1}
.who b{display:block;font-size:14.5px;font-weight:700;letter-spacing:-.01em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.who span{display:block;font-size:11px;opacity:.72;margin-top:1px}
.badge{font-size:10.5px;font-weight:700;color:#fff;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.28);padding:4px 8px;border-radius:99px;white-space:nowrap}
/* 데모 안내 */
.demo{background:#FFF6DC;border-bottom:1px solid #F0DCA4;color:#6A4A05;padding:10px 16px;font-size:12.5px;line-height:1.5;display:flex;gap:7px;align-items:flex-start}
.demo b{font-weight:800}
.demo .ic{font-size:13px;line-height:1.35}
/* 본문 */
.wrap{padding:18px 16px 118px}
.hero h1{font-size:22px;line-height:1.35;letter-spacing:-.02em;font-weight:800}
.hero p{margin-top:7px;font-size:13.5px;color:var(--sub);line-height:1.6}
.hero .pills{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.hero .pills span{font-size:11.5px;font-weight:600;color:var(--deep);background:#fff;border:1px solid var(--line);padding:5px 9px;border-radius:99px}
section{margin-top:26px}
.sec-h{display:flex;align-items:baseline;justify-content:space-between;gap:8px;margin-bottom:10px}
.sec-h h2{font-size:16.5px;font-weight:800;letter-spacing:-.02em}
.sec-h .tag{font-size:11px;color:var(--sub)}
.card{background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 6px 18px rgba(12,30,50,.05)}
/* 단가표 */
table.prices{width:100%;border-collapse:collapse;font-size:13.5px}
table.prices th,table.prices td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left}
table.prices thead th{font-size:11.5px;color:var(--sub);font-weight:700;background:#F7FAFD;border-bottom:1px solid var(--line)}
table.prices tbody tr:last-child td{border-bottom:0}
table.prices td.num{text-align:right;font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}
table.prices td small{display:block;font-weight:600;color:var(--accent);font-size:11px;margin-top:2px}
table.prices td .sub{display:block;font-weight:500;color:var(--sub);font-size:11px;margin-top:2px}
.note{font-size:11.5px;color:var(--sub);line-height:1.55;padding:9px 12px;background:#F7FAFD;border-top:1px solid var(--line);border-radius:0 0 16px 16px}
/* 선택기 */
.pick{padding:12px 14px;border-bottom:1px solid var(--line);display:flex;align-items:center;gap:12px}
.pick:last-child{border-bottom:0}
.pick .nm{flex:1;min-width:0}
.pick .nm b{display:block;font-size:14px;font-weight:700;letter-spacing:-.01em}
.pick .nm span{display:block;font-size:11.5px;color:var(--sub);margin-top:2px}
.pick .nm span.hl{color:var(--accent);font-weight:700}
.stepper{display:flex;align-items:center;gap:0;border:1px solid var(--line);border-radius:11px;overflow:hidden;background:#fff}
.stepper button{width:38px;height:38px;display:grid;place-items:center;font-size:19px;font-weight:600;color:var(--deep);background:#F7FAFD}
.stepper button:active{background:#E9F1FA}
.stepper button:disabled{color:#CBD6E2}
.stepper .val{width:34px;text-align:center;font-size:15px;font-weight:800;font-variant-numeric:tabular-nums}
/* 칩 */
.chips{display:flex;gap:7px;flex-wrap:wrap;padding:12px 14px}
.chip{font-size:13px;font-weight:600;padding:9px 13px;border-radius:11px;border:1px solid var(--line);background:#fff;color:var(--deep);min-height:40px}
.chip.on{background:var(--deep);border-color:var(--deep);color:#fff}
.chk{display:flex;gap:10px;align-items:flex-start;padding:12px 14px;border-bottom:1px solid var(--line);cursor:pointer}
.chk:last-child{border-bottom:0}
.chk input{appearance:none;-webkit-appearance:none;width:21px;height:21px;border:1.5px solid #C3D0DE;border-radius:6px;margin:1px 0 0;flex:0 0 auto;background:#fff;position:relative}
.chk input:checked{background:var(--deep);border-color:var(--deep)}
.chk input:checked::after{content:"";position:absolute;left:6px;top:2.5px;width:6px;height:11px;border:2px solid #fff;border-top:0;border-left:0;transform:rotate(42deg)}
.chk .t b{font-size:13.5px;font-weight:700;display:block}
.chk .t span{font-size:11.5px;color:var(--sub);display:block;margin-top:2px}
.chk .t .amt{color:var(--accent);font-weight:700}
/* 합계 카드 */
.total{background:var(--deep);color:#fff;border-radius:18px;padding:16px 16px 14px;box-shadow:0 12px 26px rgba(12,30,50,.18)}
.total .lb{font-size:11.5px;opacity:.75;font-weight:600}
.total .amt{font-size:30px;font-weight:800;letter-spacing:-.03em;line-height:1.2;margin-top:3px;font-variant-numeric:tabular-nums}
.total .amt em{font-style:normal;font-size:16px;font-weight:700;margin-left:2px}
.total ul{list-style:none;padding:0;margin:11px 0 0;border-top:1px solid rgba(255,255,255,.16);padding-top:10px}
.total li{font-size:12.5px;display:flex;justify-content:space-between;gap:10px;padding:3px 0;opacity:.92}
.total li b{font-variant-numeric:tabular-nums;font-weight:600}
.total .cap{font-size:11px;opacity:.68;margin-top:9px;line-height:1.5}
/* 폼 */
.form{padding:4px 14px 14px}
.fld{padding:12px 0 0}
.fld label{display:block;font-size:12.5px;font-weight:700;margin-bottom:6px;color:#2B3B4D}
.fld label i{font-style:normal;color:var(--accent);margin-left:2px}
.fld input,.fld textarea,.fld select{width:100%;font:inherit;font-size:15px;padding:12px 12px;border:1px solid #D6E0EB;border-radius:11px;background:#fff;color:var(--ink);-webkit-appearance:none;border-radius:11px}
.fld input:focus,.fld textarea:focus,.fld select:focus{outline:2px solid var(--accent);outline-offset:-1px;border-color:var(--accent)}
.fld textarea{min-height:76px;resize:vertical}
.fld .hint{font-size:11.5px;color:var(--sub);margin-top:5px}
.privacy{margin-top:14px;background:#F7FAFD;border:1px solid var(--line);border-radius:12px;padding:12px}
.privacy h3{font-size:12.5px;font-weight:800;margin-bottom:6px;color:#2B3B4D}
.privacy dl{font-size:11.5px;color:#4A5B6E;line-height:1.6}
.privacy dt{float:left;clear:left;width:56px;font-weight:700;color:#2B3B4D}
.privacy dd{margin:0 0 2px 60px}
.privacy .demo-note{margin-top:8px;font-size:11.5px;color:#7A5300;background:#FFF6DC;border:1px solid #F0DCA4;border-radius:8px;padding:8px 9px;line-height:1.5}
.agree{margin-top:10px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:0}
.btn-main{width:100%;margin-top:14px;background:var(--accent);color:#fff;font-size:16px;font-weight:800;letter-spacing:-.01em;padding:16px;border-radius:14px;box-shadow:0 8px 18px rgba(22,104,217,.22)}
.btn-main:active{transform:translateY(1px)}
.err{display:block;margin-top:9px;font-size:12px;font-weight:700;color:#C0322B}
/* 하단 고정 바 */
.bar{position:fixed;left:0;right:0;bottom:0;z-index:35;background:rgba(255,255,255,.97);border-top:1px solid var(--line);padding:10px 14px calc(10px + env(safe-area-inset-bottom));backdrop-filter:blur(8px)}
.bar .in{max-width:560px;margin:0 auto;display:flex;align-items:center;gap:12px}
.bar .v{flex:1;min-width:0}
.bar .v span{display:block;font-size:10.5px;color:var(--sub);font-weight:700}
.bar .v b{display:block;font-size:19px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.bar button{background:var(--accent);color:#fff;font-size:14px;font-weight:800;padding:13px 18px;border-radius:12px;white-space:nowrap}
/* 안내 카드 */
.info{background:#fff;border:1px solid var(--line);border-radius:14px;padding:13px 14px;font-size:12.5px;color:#3C4E61;line-height:1.65}
.info b{color:var(--deep)}
.svc{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.svc span{font-size:11.5px;color:#2B3B4D;background:#F2F7FC;border:1px solid #E1EAF3;padding:5px 9px;border-radius:8px;font-weight:600}
/* 결과 시트 */
.sheet-wrap{position:fixed;inset:0;z-index:80;background:rgba(10,22,36,.5);display:flex;align-items:flex-end;justify-content:center;padding:0}
.sheet{background:#fff;width:100%;max-width:560px;border-radius:20px 20px 0 0;padding:20px 18px calc(18px + env(safe-area-inset-bottom));max-height:88dvh;overflow:auto;animation:up .24s ease}
@keyframes up{from{transform:translateY(26px);opacity:.6}to{transform:none;opacity:1}}
.sheet .ok{width:44px;height:44px;border-radius:50%;background:#E8F6EC;color:#1D7A3D;display:grid;place-items:center;font-size:22px;font-weight:800;margin-bottom:12px}
.sheet h3{font-size:18px;font-weight:800;letter-spacing:-.02em}
.sheet .lead{font-size:13px;color:var(--sub);margin-top:6px;line-height:1.6}
.sheet .demo-box{margin-top:13px;background:#FFF6DC;border:1px solid #F0DCA4;color:#6A4A05;border-radius:12px;padding:11px 12px;font-size:12.5px;line-height:1.6}
.sheet .demo-box b{color:#5A3D00}
.sheet pre{white-space:pre-wrap;word-break:break-all;background:#F7FAFD;border:1px solid var(--line);border-radius:12px;padding:12px;font-size:12.5px;line-height:1.65;margin-top:12px;font-family:inherit;color:#25384D}
.sheet .acts{display:flex;gap:9px;margin-top:14px}
.sheet .acts button{flex:1;padding:14px;border-radius:12px;font-size:14px;font-weight:800}
.sheet .acts .copy{background:var(--deep);color:#fff}
.sheet .acts .close{background:#F1F5FA;color:#2B3B4D;border:1px solid var(--line)}
/* 푸터 */
footer{margin-top:26px;padding-top:16px;border-top:1px solid var(--line);font-size:11.5px;color:var(--sub);line-height:1.7}
footer .biz b{color:#2B3B4D}
footer .dd{margin-top:8px;color:#7A5300;background:#FFF6DC;border:1px solid #F0DCA4;border-radius:10px;padding:9px 11px;line-height:1.6}
@media (min-width:600px){body{background:#DCE5EF}}
"""

# ---------------------------------------------------------------- 인덱스 CSS
INDEX_CSS = r"""
*,*::before,*::after{box-sizing:border-box}
body{margin:0;background:#EDF2F8;color:#111C2A;font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;line-height:1.55;-webkit-font-smoothing:antialiased;word-break:keep-all}
h1,h2,p,ul{margin:0}
a{color:inherit;text-decoration:none}
.shell{max-width:720px;margin:0 auto;background:#F5F8FC;min-height:100dvh;padding:0 0 40px;box-shadow:0 0 60px rgba(12,30,50,.10)}
.head{background:linear-gradient(140deg,#0C1E31,#123A5E 60%,#15507F);color:#fff;padding:26px 20px 22px}
.head .k{font-size:11.5px;font-weight:700;letter-spacing:.06em;opacity:.72}
.head h1{font-size:23px;font-weight:800;letter-spacing:-.02em;margin-top:7px;line-height:1.35}
.head p{font-size:13px;opacity:.82;margin-top:8px;line-height:1.6}
.demo{margin:0 20px;margin-top:-12px;position:relative;background:#FFF6DC;border:1px solid #F0DCA4;color:#6A4A05;border-radius:12px;padding:11px 13px;font-size:12.5px;line-height:1.6;box-shadow:0 6px 16px rgba(12,30,50,.07)}
.grid{padding:18px 20px 0;display:grid;gap:12px}
@media(min-width:640px){.grid{grid-template-columns:1fr 1fr}}
.item{display:block;background:#fff;border:1px solid #E2E9F2;border-radius:16px;padding:16px;box-shadow:0 6px 16px rgba(12,30,50,.05)}
.item .no{font-size:11px;font-weight:800;color:#fff;background:#123A5E;border-radius:7px;padding:3px 7px;display:inline-block}
.item .nm{font-size:17px;font-weight:800;letter-spacing:-.02em;margin-top:9px}
.item .mt{font-size:12px;color:#64798F;margin-top:3px}
.item .px{font-size:12.5px;color:#25384D;margin-top:10px;background:#F4F8FC;border:1px solid #E6EDF5;border-radius:10px;padding:9px 10px;line-height:1.55}
.item .go{display:flex;align-items:center;justify-content:space-between;margin-top:12px;font-size:13px;font-weight:800;color:#1668D9}
.item .go span{font-weight:700;color:#8AA0B6;font-size:11.5px}
.foot{padding:22px 20px 0;font-size:11.5px;color:#64798F;line-height:1.7}
.foot b{color:#2B3B4D}
"""

# ---------------------------------------------------------------- 공통 JS
BASE_JS = r"""
var $=function(s,r){return (r||document).querySelector(s)};
var won=function(n){return Number(n).toLocaleString('ko-KR')};
function fmtInputPhone(el){el.addEventListener('input',function(){var v=el.value.replace(/[^0-9]/g,'').slice(0,11);if(v.length>7)el.value=v.slice(0,3)+'-'+v.slice(3,v.length-4)+'-'+v.slice(-4);else if(v.length>3)el.value=v.slice(0,3)+'-'+v.slice(3);else el.value=v;});}
function copyText(t){
  if(navigator.clipboard&&navigator.clipboard.writeText){return navigator.clipboard.writeText(t).then(function(){return true}).catch(function(){return fallbackCopy(t)});}
  return Promise.resolve(fallbackCopy(t));
}
function fallbackCopy(t){try{var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.top='-1000px';document.body.appendChild(ta);ta.select();document.execCommand('copy');document.body.removeChild(ta);return true;}catch(e){return false;}}
function openSheet(html){var w=$('#sheetWrap');$('#sheetBody').innerHTML=html;w.hidden=false;document.body.style.overflow='hidden';w.scrollTop=0;}
function closeSheet(){var w=$('#sheetWrap');w.hidden=true;document.body.style.overflow='';}
"""

def page(*, slug, title, desc, deep, accent, accent_soft, bg, line, biz, region, body, js, price_notes):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="{deep}">
<meta name="robots" content="noindex,nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
:root{{--deep:{deep};--accent:{accent};--accent-soft:{accent_soft};--bg:{bg};--line:{line};--ink:#111C2A;--sub:#64798F}}
{BASE_CSS}
</style>
</head>
<body>
<div class="shell">
  <header class="top">
    <div class="row">
      <div class="mark">{biz[:1]}</div>
      <div class="who"><b>{biz}</b><span>{region}</span></div>
      <span class="badge">체험용 화면</span>
    </div>
  </header>
  <div class="demo"><span class="ic">※</span><span><b>본 화면은 시범 데모입니다.</b> 실제 금액은 현장 확인 후 확정됩니다.</span></div>
  <main class="wrap">
{body}
  </main>
  <footer style="padding:0 16px 96px">
    <div class="biz">상호 <b>{biz}</b> · 지역 {region}<br>{price_notes}</div>
    <div class="dd">※ 본 화면은 시범 데모입니다. 실제 금액은 현장 확인 후 확정됩니다.<br>사장님께 보여드리기 위해 만든 체험용 화면이며, 여기서 입력한 내용은 실제 업체로 전송·저장되지 않습니다.</div>
  </footer>
  <div class="bar"><div class="in">
    <div class="v"><span>예상 금액</span><b id="barAmt">0원</b></div>
    <button type="button" onclick="document.getElementById('formSec').scrollIntoView({{behavior:'smooth'}})">견적 남기기</button>
  </div></div>
</div>
<div id="sheetWrap" class="sheet-wrap" hidden>
  <div class="sheet" role="dialog" aria-modal="true" aria-label="견적 내용 확인">
    <div id="sheetBody"></div>
  </div>
</div>
<script>
{BASE_JS}
{js}
</script>
</body>
</html>
"""

# ---------------------------------------------------------------- 공통 폼/동의/결과
FORM_BLOCK = r"""
<section id="formSec">
  <div class="sec-h"><h2>이 견적으로 상담 받기</h2><span class="tag">연락처만 남겨주세요</span></div>
  <form class="card form" id="qForm" novalidate>
    <div class="fld"><label for="nm">성함<i>*</i></label><input id="nm" name="name" autocomplete="name" placeholder="예) 홍길동"></div>
    <div class="fld"><label for="ph">연락처<i>*</i></label><input id="ph" name="phone" inputmode="numeric" autocomplete="tel" placeholder="010-0000-0000"><div class="hint">통화가 어려우시면 문자로 안내드립니다.</div></div>
    <div class="fld"><label for="dt">희망 날짜</label><input id="dt" name="date" type="date"><div class="hint">비워두셔도 됩니다. 일정은 상담 후 조율합니다.</div></div>
    <div class="fld"><label for="memo">요청사항</label><textarea id="memo" name="memo" placeholder="예) 34평 아파트, 주말 오전 희망"></textarea></div>

    <div class="privacy">
      <h3>개인정보 수집·이용 안내</h3>
      <dl>
        <dt>수집 목적</dt><dd>견적 상담, 연락, 방문 일정 조율</dd>
        <dt>수집 항목</dt><dd>성함, 연락처, 희망 날짜, 요청사항(선택)</dd>
        <dt>보관 기간</dt><dd>상담 완료 후 6개월 이내 파기(법령상 보존 의무가 있는 경우 해당 기간)</dd>
        <dt>거부 권리</dt><dd>동의를 거부하실 수 있으며, 이 경우 견적 상담이 제한됩니다.</dd>
      </dl>
      <div class="demo-note">이 화면은 체험용입니다. 입력하신 내용은 서버로 보내지 않고, 화면에서 확인만 됩니다.</div>
    </div>
    <div class="agree">
      <label class="chk" for="agree">
        <input type="checkbox" id="agree">
        <span class="t"><b>개인정보 수집·이용에 동의합니다.</b><span>위 내용을 확인했으며, 견적 상담을 위해 연락받는 것에 동의합니다. (필수)</span></span>
      </label>
    </div>
    <span class="err" id="err" hidden></span>
    <button type="submit" class="btn-main">견적 내용 확인하기</button>
  </form>
</section>
"""

def form_js(biz_name, ask_line):
    return r"""
var f=$('#qForm');
fmtInputPhone($('#ph'));
function summaryLine(){return window.__summary?window.__summary():''}
f.addEventListener('submit',function(e){
  e.preventDefault();
  var err=$('#err');err.hidden=true;
  var nm=$('#nm').value.trim(), ph=$('#ph').value.replace(/[^0-9]/g,'');
  if(nm.length<1){err.textContent='성함을 입력해 주세요.';err.hidden=false;$('#nm').focus();return;}
  if(ph.length<10){err.textContent='연락처를 정확히 입력해 주세요.';err.hidden=false;$('#ph').focus();return;}
  if(!$('#agree').checked){err.textContent='개인정보 수집·이용 동의에 체크해 주세요.';err.hidden=false;return;}
  var dt=$('#dt').value?$('#dt').value:'상담 후 조율';
  var memo=$('#memo').value.trim()||'-';
  var txt='['+__BIZ__+'] 견적 문의'+'\n'+
    '· 성함: '+nm+'\n'+
    '· 연락처: '+$('#ph').value+'\n'+
    '· 희망일: '+dt+'\n'+
    '· 요청사항: '+memo+'\n\n'+
    summaryLine();
  window.__lastText=txt;
  openSheet('<div class="ok">✓</div>'+
    '<h3>견적 내용이 정리되었습니다</h3>'+
    '<p class="lead">아래 내용을 그대로 복사해 카카오톡이나 문자로 보내보실 수 있습니다.</p>'+
    '<div class="demo-box"><b>지금은 체험용 화면입니다.</b><br>사장님께 실제로 전송되지 않았고, 어디에도 저장되지 않았습니다. 실제로 쓰실 때는 이 버튼이 사장님 카톡·문자로 바로 연결됩니다.</div>'+
    '<pre id="sumTxt"></pre>'+
    '<div class="acts"><button type="button" class="copy" id="btnCopy">내용 복사</button><button type="button" class="close" onclick="closeSheet()">닫기</button></div>');
  $('#sumTxt').textContent=window.__lastText;
  $('#btnCopy').onclick=function(){copyText(window.__lastText).then(function(ok){var b=$('#btnCopy');b.textContent=ok?'복사되었습니다':'복사가 안 되면 길게 눌러 선택해 주세요';setTimeout(function(){b.textContent='내용 복사'},2200);});};
});
""" + f"\nvar __BIZ__={json.dumps(biz_name, ensure_ascii=False)};\n"

# ================================================================ 1. 맑은숨클린
def build_malgeunsam():
    units = [
        ("wall",  "벽걸이 에어컨", 70000, 2, 60000, "2대 이상 대당 60,000원"),
        ("stand", "스탠드 에어컨", 120000, 0, 0, ""),
        ("two",   "벽걸이+스탠드 2in1", 170000, 0, 0, ""),
        ("way1",  "시스템 1way", 90000, 3, 70000, "3대 이상 대당 70,000원"),
        ("way4",  "시스템 4way", 140000, 3, 120000, "3대 이상 대당 120,000원"),
    ]
    rows = "".join(
        f"""<tr><td>{n}<small>{note}</small></td><td class="num">{won(p)}원</td></tr>""" if note else
        f"""<tr><td>{n}</td><td class="num">{won(p)}원</td></tr>"""
        for (k, n, p, bm, bp, note) in units)
    picks = "".join(f"""
      <div class="pick" data-k="{k}">
        <div class="nm"><b>{n}</b><span data-sub="{k}">{('대당 ' + won(p) + '원' + (' · ' + note if note else ''))}</span></div>
        <div class="stepper">
          <button type="button" data-act="minus" data-k="{k}" aria-label="{n} 줄이기">−</button>
          <span class="val" id="q_{k}">0</span>
          <button type="button" data-act="plus" data-k="{k}" aria-label="{n} 늘리기">+</button>
        </div>
      </div>""" for (k, n, p, bm, bp, note) in units)

    body = f"""
    <div class="hero">
      <h1>기종과 대수만 고르면<br>예상 금액이 바로 나옵니다</h1>
      <p>광주 북구·매곡동에서 에어컨·냉장고 분해세척을 하는 {PAGE_BIZ['malgeunsam']}입니다. 대수 할인까지 자동으로 계산해 드립니다.</p>
      <div class="pills"><span>분해 고압세척</span><span>2대 이상 대수 할인</span><span>냉장고 분해세척</span></div>
    </div>

    <section>
      <div class="sec-h"><h2>기종별 단가</h2><span class="tag">업체 공개 단가</span></div>
      <div class="card" style="overflow:hidden">
        <table class="prices">
          <thead><tr><th>기종</th><th style="text-align:right">1대 기준</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        <div class="note">표시된 금액은 사장님이 공개하신 단가입니다. 설치 형태·오염 상태에 따라 현장에서 달라질 수 있습니다.</div>
      </div>
    </section>

    <section>
      <div class="sec-h"><h2>우리 집은 얼마일까요?</h2><span class="tag">대수 선택</span></div>
      <div class="card">{picks}
        <label class="chk"><input type="checkbox" id="optFridge"><span class="t"><b>냉장고 분해세척도 함께</b><span>금액은 현장 확인 후 안내드립니다.</span></span></label>
      </div>
      <div class="total" style="margin-top:12px">
        <div class="lb">예상 금액</div>
        <div class="amt" id="tot">0<em>원</em></div>
        <ul id="brk"></ul>
        <div class="cap">대수 할인이 자동 적용된 금액입니다. 실제 금액은 현장 확인 후 확정됩니다.</div>
      </div>
    </section>

    <section>
      <div class="info"><b>작업 중에는 전화를 못 받는 경우가 많습니다.</b><br>아래에 남겨주시면 작업이 끝난 뒤 순서대로 연락드립니다. 급하신 경우 카톡·문자로 남겨주셔도 됩니다.</div>
    </section>
    {FORM_BLOCK}
    """
    js = """
var U = """ + json.dumps([{ "k":k,"n":n,"p":p,"bm":bm,"bp":bp,"note":note } for (k,n,p,bm,bp,note) in units], ensure_ascii=False) + """;
var Q = {}; U.forEach(function(u){Q[u.k]=0});
function breakdown(){
  var lines=[], total=0, disc=[];
  U.forEach(function(u){
    var q=Q[u.k]; if(!q) return;
    var unit=u.p;
    if(u.bm && q>=u.bm){unit=u.bp; disc.push(u.n+' '+q+'대 → 대당 '+won(u.bp)+'원');}
    var amt=unit*q; total+=amt;
    lines.push('<li><span>'+u.n+' × '+q+'대</span><b>'+won(amt)+'원</b></li>');
  });
  if($('#optFridge').checked) lines.push('<li><span>냉장고 분해세척</span><b>현장 확인</b></li>');
  return {lines:lines,total:total,disc:disc};
}
function render(){
  var r=breakdown();
  U.forEach(function(u){
    var el=$('#q_'+u.k); el.textContent=Q[u.k];
    var sub=document.querySelector('[data-sub="'+u.k+'"]');
    if(u.bm && Q[u.k]>=u.bm){sub.innerHTML='<b>'+u.n+' '+Q[u.k]+'대 → 대당 '+won(u.bp)+'원 적용</b>';sub.className='hl';}
    else{sub.textContent='대당 '+won(u.p)+'원'+(u.note?' · '+u.note:'');sub.className='';}
  });
  $('#tot').innerHTML=won(r.total)+'<em>원</em>';
  $('#barAmt').textContent=won(r.total)+'원';
  $('#brk').innerHTML=r.lines.join('')+(r.disc.length?'<li style="opacity:.75"><span>'+r.disc.join(' / ')+'</span><b>할인 적용</b></li>':'');
}
document.querySelectorAll('.stepper button').forEach(function(b){
  b.addEventListener('click',function(){
    var k=b.dataset.k, act=b.dataset.act;
    Q[k]=Math.max(0,Math.min(12,Q[k]+(act==='plus'?1:-1)));
    render();
  });
});
$('#optFridge').addEventListener('change',render);
render();
window.__summary=function(){
  var r=breakdown(), out=['· 예상 금액: '+won(r.total)+'원 (현장 확인 후 확정)','','[선택 내역]'];
  U.forEach(function(u){if(Q[u.k])out.push('- '+u.n+' '+Q[u.k]+'대');});
  if($('#optFridge').checked)out.push('- 냉장고 분해세척 (현장 확인)');
  if(!r.lines.length)out.push('- 아직 기종을 선택하지 않았습니다.');
  if(r.disc.length)out.push('','[할인] '+r.disc.join(', '));
  return out.join('\\n');
};
""" + form_js(PAGE_BIZ['malgeunsam'], "")
    return page(slug="malgeunsam", title="에어컨 청소 예상 견적 | 맑은숨클린 (광주 북구)",
                desc="에어컨 기종과 대수만 고르면 예상 금액이 바로 나옵니다. 광주 북구 맑은숨클린 에어컨 분해세척.",
                deep="#0E3A46", accent="#0E7C86", accent_soft="#E6F4F5", bg="#F2F7F9", line="#DCE8EC",
                biz=PAGE_BIZ['malgeunsam'], region="광주 북구 매곡동 · 에어컨 청소",
                body=body, js=js,
                price_notes="공개 단가: 벽걸이 7만(2대 이상 대당 6만) · 스탠드 12만 · 2in1 17만 · 1way 9만(3대 이상 7만) · 4way 14만(3대 이상 12만)")

# ================================================================ 2. 수정클린
def build_sujeong():
    units = [
        ("wall",  "벽걸이 에어컨", 80000, 0, 0, ""),
        ("stand", "스탠드 에어컨", 130000, 0, 0, ""),
        ("two",   "벽걸이+스탠드 2in1", 180000, 0, 0, ""),
        ("way1",  "시스템 1way", 100000, 0, 0, ""),
        ("way4",  "시스템 4way", 140000, 0, 0, ""),
    ]
    rows = "".join(f"""<tr><td>{n}</td><td class="num">{won(p)}원</td></tr>""" for (k,n,p,bm,bp,note) in units)
    picks = "".join(f"""
      <div class="pick" data-k="{k}">
        <div class="nm"><b>{n}</b><span data-sub="{k}">대당 {won(p)}원</span></div>
        <div class="stepper">
          <button type="button" data-act="minus" data-k="{k}" aria-label="{n} 줄이기">−</button>
          <span class="val" id="q_{k}">0</span>
          <button type="button" data-act="plus" data-k="{k}" aria-label="{n} 늘리기">+</button>
        </div>
      </div>""" for (k,n,p,bm,bp,note) in units)

    body = f"""
    <div class="hero">
      <h1>기종과 대수만 고르면<br>예상 금액이 바로 나옵니다</h1>
      <p>서울 중랑구 망우동에서 부부가 직접 방문해 에어컨을 분해세척하는 {PAGE_BIZ['sujeong']}입니다. 기종별 단가가 정해져 있어 미리 금액을 확인하실 수 있습니다.</p>
      <div class="pills"><span>부부 2인 직접 방문</span><span>기종별 공개 단가</span><span>카카오톡 상담</span></div>
    </div>

    <section>
      <div class="sec-h"><h2>기종별 단가</h2><span class="tag">업체 공개 단가</span></div>
      <div class="card" style="overflow:hidden">
        <table class="prices">
          <thead><tr><th>기종</th><th style="text-align:right">1대 기준</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        <div class="note">표시된 금액은 사장님이 공개하신 단가입니다. 설치 형태·오염 상태에 따라 현장에서 달라질 수 있습니다.</div>
      </div>
    </section>

    <section>
      <div class="sec-h"><h2>우리 집은 얼마일까요?</h2><span class="tag">대수 선택</span></div>
      <div class="card">{picks}
        <label class="chk"><input type="checkbox" id="optExtra"><span class="t"><b>실외기·배관 청소도 함께</b><span>금액은 현장 확인 후 안내드립니다.</span></span></label>
      </div>
      <div class="total" style="margin-top:12px">
        <div class="lb">예상 금액</div>
        <div class="amt" id="tot">0<em>원</em></div>
        <ul id="brk"></ul>
        <div class="cap">실제 금액은 현장 확인 후 확정됩니다. 방문 전 통화로 한 번 더 확인해 드립니다.</div>
      </div>
    </section>

    <section>
      <div class="info"><b>현장에 계실 때는 전화를 못 받으실 수 있습니다.</b><br>아래에 남겨주시면 확인 후 순서대로 연락드립니다. 카카오톡 채널로 문의하셔도 됩니다.</div>
    </section>
    {FORM_BLOCK}
    """
    js = """
var U = """ + json.dumps([{ "k":k,"n":n,"p":p } for (k,n,p,bm,bp,note) in units], ensure_ascii=False) + """;
var Q = {}; U.forEach(function(u){Q[u.k]=0});
function breakdown(){
  var lines=[], total=0;
  U.forEach(function(u){var q=Q[u.k];if(!q)return;var amt=u.p*q;total+=amt;
    lines.push('<li><span>'+u.n+' × '+q+'대</span><b>'+won(amt)+'원</b></li>');});
  if($('#optExtra').checked) lines.push('<li><span>실외기·배관 청소</span><b>현장 확인</b></li>');
  return {lines:lines,total:total};
}
function render(){
  var r=breakdown();
  U.forEach(function(u){$('#q_'+u.k).textContent=Q[u.k];});
  $('#tot').innerHTML=won(r.total)+'<em>원</em>';
  $('#barAmt').textContent=won(r.total)+'원';
  $('#brk').innerHTML=r.lines.join('');
}
document.querySelectorAll('.stepper button').forEach(function(b){
  b.addEventListener('click',function(){var k=b.dataset.k,act=b.dataset.act;
    Q[k]=Math.max(0,Math.min(12,Q[k]+(act==='plus'?1:-1)));render();});
});
$('#optExtra').addEventListener('change',render);
render();
window.__summary=function(){
  var r=breakdown(),out=['· 예상 금액: '+won(r.total)+'원 (현장 확인 후 확정)','','[선택 내역]'];
  U.forEach(function(u){if(Q[u.k])out.push('- '+u.n+' '+Q[u.k]+'대');});
  if($('#optExtra').checked)out.push('- 실외기·배관 청소 (현장 확인)');
  if(!r.lines.length)out.push('- 아직 기종을 선택하지 않았습니다.');
  return out.join('\\n');
};
""" + form_js(PAGE_BIZ['sujeong'], "")
    return page(slug="sujeong", title="에어컨 청소 예상 견적 | 수정클린 (서울 중랑)",
                desc="에어컨 기종과 대수만 고르면 예상 금액이 바로 나옵니다. 서울 중랑구 수정클린 에어컨 분해세척.",
                deep="#17283F", accent="#1F5FA8", accent_soft="#E8F0FA", bg="#F4F7FB", line="#DFE7F1",
                biz=PAGE_BIZ['sujeong'], region="서울 중랑구 망우동 · 에어컨 청소",
                body=body, js=js,
                price_notes="공개 단가: 벽걸이 8만 · 스탠드 13만 · 2in1 18만 · 시스템 1way 10만 · 4way 14만")

# ================================================================ 3. 클린청소
def build_klin():
    body = f"""
    <div class="hero">
      <h1>평수와 옵션만 고르면<br>예상 금액이 바로 나옵니다</h1>
      <p>광주 서구 화정동에서 입주·거주·사무실 청소를 하는 {PAGE_BIZ['klin']}입니다. 외창·곰팡이처럼 추가되는 항목도 미리 확인하실 수 있습니다.</p>
      <div class="pills"><span>고온고압 스팀</span><span>피톤치드 서비스</span><span>24시간 연락 가능</span></div>
    </div>

    <section>
      <div class="sec-h"><h2>단가 안내</h2><span class="tag">업체 공개 단가</span></div>
      <div class="card" style="overflow:hidden">
        <table class="prices">
          <thead><tr><th>항목</th><th style="text-align:right">금액</th></tr></thead>
          <tbody>
            <tr><td>사무실 청소<small>평당 10,000원부터 · 청소범위·집기류·오염도에 따라 차등</small></td><td class="num">평당 1만원~</td></tr>
            <tr><td>입주·거주 청소<small>공급면적 기준 · 현장 확인 후 확정</small></td><td class="num">별도 문의</td></tr>
            <tr><td>아파트 외창 청소<small>거실 외창 기준</small></td><td class="num">100,000원~</td></tr>
            <tr><td>곰팡이·스티커 제거<small>범위에 따라 추가</small></td><td class="num">현장 확인</td></tr>
            <tr><td>원룸 청소<small>실내 전체(가전 내부·외창 제외)</small></td><td class="num">별도 문의</td></tr>
          </tbody>
        </table>
        <div class="note">표시된 금액은 사장님이 공개하신 단가입니다. 아래 계산기는 평당 1만 원을 기준으로 잡은 예상 금액이며, 실제 금액은 현장 확인 후 확정됩니다.</div>
      </div>
    </section>

    <section>
      <div class="sec-h"><h2>우리 집은 얼마일까요?</h2><span class="tag">평수·옵션 선택</span></div>
      <div class="card">
        <div class="pick" style="display:block">
          <div class="nm" style="margin-bottom:9px"><b>청소 종류</b><span>공간에 맞게 골라주세요.</span></div>
          <div class="chips" id="kindChips" style="padding:0">
            <button type="button" class="chip on" data-kind="입주청소">입주청소</button>
            <button type="button" class="chip" data-kind="거주청소">거주청소</button>
            <button type="button" class="chip" data-kind="사무실·상가">사무실·상가</button>
            <button type="button" class="chip" data-kind="원룸·오피스텔">원룸·오피스텔</button>
          </div>
          <div class="hint" id="kindHint" style="font-size:11.5px;color:#64798F;margin-top:8px">공실 상태에서 새로 들어가는 집 청소입니다.</div>
        </div>
        <div class="pick">
          <div class="nm"><b>공급면적</b><span>평수로 선택해 주세요.</span></div>
          <div class="stepper">
            <button type="button" id="pyMinus" aria-label="평수 줄이기">−</button>
            <span class="val" id="pyVal" style="width:46px">24</span>
            <button type="button" id="pyPlus" aria-label="평수 늘리기">+</button>
          </div>
        </div>
        <label class="chk"><input type="checkbox" id="optWindow"><span class="t"><b>아파트 외창 청소 추가</b><span>거실 외창 기준 <span class="amt">100,000원~</span> · 창 개수에 따라 달라질 수 있습니다.</span></span></label>
        <label class="chk"><input type="checkbox" id="optMold"><span class="t"><b>곰팡이 제거가 필요해요</b><span>욕실·창틀 등 범위에 따라 추가요금이 있습니다(현장 확인).</span></span></label>
        <label class="chk"><input type="checkbox" id="optSticker"><span class="t"><b>스티커·페인트 자국 제거</b><span>범위에 따라 추가요금이 있습니다(현장 확인).</span></span></label>
      </div>
      <div class="total" style="margin-top:12px">
        <div class="lb" id="totKind">입주청소 예상 금액</div>
        <div class="amt" id="tot">0<em>원</em></div>
        <ul id="brk"></ul>
        <div class="cap">평당 10,000원 기준 예상 금액입니다. 실제 금액은 현장 확인 후 확정됩니다.</div>
      </div>
    </section>

    <section>
      <div class="info"><b>고온고압 스팀과 피톤치드 서비스가 함께 들어갑니다.</b><br>친환경 세제를 사용하며, 청소 범위와 오염도에 따라 금액이 달라집니다. 사진을 보내주시면 더 정확히 안내드립니다.</div>
    </section>
    {FORM_BLOCK}
    """
    js = """
var PER=10000, MINP=7, MAXP=80;
var S={kind:'입주청소', pyeong:24};
var HINT={'입주청소':'공실 상태에서 새로 들어가는 집 청소입니다.','거주청소':'살림이 있는 상태의 청소입니다. 짐의 양에 따라 달라집니다.','사무실·상가':'집기류와 오염도에 따라 차등 적용됩니다.','원룸·오피스텔':'소형 평수는 별도 문의로 안내드립니다.'};
function render(){
  var base=S.pyeong*PER, lines=['<li><span>기본 청소 '+S.pyeong+'평 × 10,000원</span><b>'+won(base)+'원</b></li>'];
  var total=base;
  if($('#optWindow').checked){total+=100000;lines.push('<li><span>아파트 외창 청소</span><b>100,000원~</b></li>');}
  if($('#optMold').checked)lines.push('<li><span>곰팡이 제거</span><b>현장 확인</b></li>');
  if($('#optSticker').checked)lines.push('<li><span>스티커·페인트 제거</span><b>현장 확인</b></li>');
  $('#tot').innerHTML=won(total)+'<em>원</em>';
  $('#barAmt').textContent=won(total)+'원';
  $('#brk').innerHTML=lines.join('');
  $('#totKind').textContent=S.kind+' 예상 금액';
  $('#pyVal').textContent=S.pyeong;
  $('#kindHint').textContent=HINT[S.kind];
  document.querySelectorAll('#kindChips .chip').forEach(function(c){c.classList.toggle('on',c.dataset.kind===S.kind);});
}
document.querySelectorAll('#kindChips .chip').forEach(function(c){c.addEventListener('click',function(){S.kind=c.dataset.kind;render();});});
$('#pyMinus').addEventListener('click',function(){S.pyeong=Math.max(MINP,S.pyeong-1);render();});
$('#pyPlus').addEventListener('click',function(){S.pyeong=Math.min(MAXP,S.pyeong+1);render();});
['optWindow','optMold','optSticker'].forEach(function(id){$('#'+id).addEventListener('change',render);});
render();
window.__summary=function(){
  var base=S.pyeong*PER,total=base,items=['- 기본 청소 '+won(base)+'원'];
  if($('#optWindow').checked){total+=100000;items.push('- 아파트 외창 청소 100,000원~');}
  if($('#optMold').checked)items.push('- 곰팡이 제거 (현장 확인)');
  if($('#optSticker').checked)items.push('- 스티커·페인트 제거 (현장 확인)');
  return ['· 청소 종류: '+S.kind,'· 공급면적: '+S.pyeong+'평','· 예상 금액: '+won(total)+'원 (현장 확인 후 확정)','','[선택 내역]'].concat(items).join('\\n');
};
""" + form_js(PAGE_BIZ['klin'], "")
    return page(slug="klin", title="입주·거주청소 예상 견적 | 클린청소 (광주 서구)",
                desc="평수와 옵션만 고르면 입주·거주청소 예상 금액이 바로 나옵니다. 광주 서구 클린청소.",
                deep="#1D3B33", accent="#1F7A5C", accent_soft="#E6F3EE", bg="#F3F8F5", line="#DCE9E3",
                biz=PAGE_BIZ['klin'], region="광주 서구 화정동 · 입주·거주청소",
                body=body, js=js,
                price_notes="공개 단가: 사무실 평당 1만 원부터 · 아파트 외창 10만 원부터 · 곰팡이·스티커 제거는 추가요금")

# ================================================================ 4. 우림도배
WOORIM = {
14:[77,100,42,49],15:[82,103,44,52],16:[85,115,46,55],17:[88,120,49,58],18:[91,125,51,61],
19:[94,133,54,64],20:[95,136,56,67],21:[96,140,58,70],22:[97,150,61,73],23:[98,160,63,76],
24:[101,163,66,79],25:[103,168,68,82],26:[106,170,70,85],27:[121,177,73,88],28:[124,180,75,91],
29:[126,183,78,94],30:[128,185,80,97],31:[130,195,82,100],32:[132,196,85,103],33:[136,198,87,106],
34:[140,200,90,109],35:[142,202,92,112],36:[144,204,94,115],37:[154,207,97,118],38:[156,214,99,120],
39:[159,218,102,123],40:[161,222,104,126],41:[164,224,106,129],42:[166,242,109,132],43:[169,245,111,135],
44:[171,247,114,138],45:[173,259,116,141],46:[176,272,118,144],47:[178,276,121,147],48:[180,288,123,150],
49:[181,290,126,153],50:[182,292,128,156],51:[187,296,130,159],52:[190,303,133,162],53:[193,305,135,165],
54:[196,310,138,168],55:[201,318,140,171],56:[204,322,142,174],57:[211,324,145,177],58:[214,326,147,180],
59:[216,328,150,183],60:[218,330,152,186],61:[220,332,154,189],62:[223,336,157,192],63:[225,340,159,194],
64:[227,344,162,197],65:[230,347,164,200],
}
def build_woorim():
    rows = "".join(
        f"""<tr><td>{k}평</td><td class="num">{w[0]}만</td><td class="num">{w[1]}만</td><td class="num">{w[2]}만</td><td class="num">{w[3]}만</td></tr>"""
        for k, w in WOORIM.items() if k in (14,18,20,24,28,30,34,40,50,65))
    body = f"""
    <div class="hero">
      <h1>평수만 눌러보세요<br>도배 시공비가 바로 나옵니다</h1>
      <p>일산·파주·김포만 시공하는 {PAGE_BIZ['woorim']}입니다. 블로그에 공개한 평수별 시공비 표를 그대로 옮겨, 손님이 직접 확인하실 수 있게 했습니다.</p>
      <div class="pills"><span>일산·파주·김포</span><span>합지·실크·장판·데코</span><span>평수별 공개 단가</span></div>
    </div>

    <section>
      <div class="sec-h"><h2>평수별 시공비</h2><span class="tag">업체 공개 표</span></div>
      <div class="card" style="overflow:hidden">
        <table class="prices">
          <thead><tr><th>평수</th><th style="text-align:right">합지</th><th style="text-align:right">실크</th><th style="text-align:right">장판</th><th style="text-align:right">데코</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        <div class="note">사장님이 블로그에 공개하신 표(2025년 3월 기준) 중 일부입니다. 14평~65평 전체는 아래에서 평수를 고르면 바로 확인됩니다.</div>
      </div>
    </section>

    <section>
      <div class="sec-h"><h2>우리 집은 얼마일까요?</h2><span class="tag">평수·벽지 선택</span></div>
      <div class="card">
        <div class="pick">
          <div class="nm"><b>평수</b><span>전체 도배 기준입니다.</span></div>
          <div class="stepper">
            <button type="button" id="pyMinus" aria-label="평수 줄이기">−</button>
            <span class="val" id="pyVal" style="width:52px">24</span>
            <button type="button" id="pyPlus" aria-label="평수 늘리기">+</button>
          </div>
        </div>
        <div class="pick" style="display:block">
          <div class="nm" style="margin-bottom:9px"><b>벽지 종류</b><span>바닥재(장판·데코)도 같은 표에서 확인됩니다.</span></div>
          <div class="chips" id="kindChips" style="padding:0">
            <button type="button" class="chip on" data-i="0">합지</button>
            <button type="button" class="chip" data-i="1">실크</button>
            <button type="button" class="chip" data-i="2">장판</button>
            <button type="button" class="chip" data-i="3">데코타일</button>
          </div>
        </div>
        <div style="padding:12px 14px;border-top:1px solid var(--line)">
          <div style="font-size:11.5px;color:var(--sub);font-weight:700;margin-bottom:7px" id="tblCap">24평 기준 표</div>
          <div class="chips" id="rowChips" style="padding:0"></div>
        </div>
      </div>
      <div class="total" style="margin-top:12px">
        <div class="lb" id="totKind">24평 · 합지 시공비</div>
        <div class="amt" id="tot">0<em>만원</em></div>
        <div class="cap">철거·몰딩·가구 이동 등은 포함되지 않은 표 기준 금액입니다. 실제 금액은 현장 확인(실측) 후 확정됩니다.</div>
      </div>
    </section>

    <section>
      <div class="info"><b>같은 평수라도 벽 상태에 따라 달라집니다.</b><br>곰팡이·누수 자국, 들뜬 벽지, 짐이 있는 집은 정리 작업이 붙습니다. 사진이나 평수를 남겨주시면 실측 전에 범위를 잡아드립니다.</div>
    </section>
    {FORM_BLOCK}
    """
    js = """
var TB=""" + json.dumps(WOORIM) + """;
var NAMES=['합지','실크','장판','데코타일'];
var S={pyeong:24,i:0};
function render(){
  var row=TB[String(S.pyeong)];
  $('#pyVal').textContent=S.pyeong;
  $('#totKind').textContent=S.pyeong+'평 · '+NAMES[S.i]+' 시공비';
  $('#tot').innerHTML=row[S.i]+'<em>만원</em>';
  $('#barAmt').textContent=won(row[S.i]*10000)+'원';
  $('#tblCap').textContent=S.pyeong+'평 기준 표 (단위: 만원)';
  $('#rowChips').innerHTML=NAMES.map(function(n,i){
    return '<span class="chip'+(i===S.i?' on':'')+'" style="cursor:default">'+n+' '+row[i]+'만</span>';}).join('');
  document.querySelectorAll('#kindChips .chip').forEach(function(c){c.classList.toggle('on',Number(c.dataset.i)===S.i);});
}
document.querySelectorAll('#kindChips .chip').forEach(function(c){c.addEventListener('click',function(){S.i=Number(c.dataset.i);render();});});
$('#pyMinus').addEventListener('click',function(){S.pyeong=Math.max(14,S.pyeong-1);render();});
$('#pyPlus').addEventListener('click',function(){S.pyeong=Math.min(65,S.pyeong+1);render();});
render();
window.__summary=function(){
  var row=TB[String(S.pyeong)];
  return ['· 평수: '+S.pyeong+'평','· 종류: '+NAMES[S.i],'· 예상 시공비: '+row[S.i]+'만원','· 다른 종류: '+NAMES.map(function(n,i){return n+' '+row[i]+'만'}).join(' / '),'','※ 실제 금액은 현장 확인 후 확정됩니다.'].join('\\n');
};
""" + form_js(PAGE_BIZ['woorim'], "")
    return page(slug="woorim", title="도배 시공비 예상 견적 | 우림도배 (일산)",
                desc="평수만 고르면 도배 시공비가 바로 나옵니다. 일산·파주·김포 우림도배 평수별 공개 단가.",
                deep="#3A2A1E", accent="#8A5A2B", accent_soft="#F6EFE6", bg="#FAF7F2", line="#E8DFD3",
                biz=PAGE_BIZ['woorim'], region="경기 고양시 일산동구 · 도배·장판",
                body=body, js=js,
                price_notes="공개 표: 14평 합지 77만·실크 100만 · 24평 101만·163만 · 34평 140만·200만 · 50평 182만·292만 · 65평 230만·347만")

PAGE_BIZ = {
    "malgeunsam": "맑은숨클린",
    "sujeong": "수정클린",
    "klin": "클린청소",
    "woorim": "우림도배",
}

# ================================================================ 인덱스
def build_index():
    items = [
        ("01", "맑은숨클린", "에어컨 청소 · 광주 북구 매곡동", "malgeunsam/",
         "벽걸이 7만 · 스탠드 12만 · 2in1 17만<br>2대 이상 대당 6만 원 자동 할인"),
        ("02", "수정클린", "에어컨 청소 · 서울 중랑구 망우동", "sujeong/",
         "벽걸이 8만 · 스탠드 13만 · 투인원 18만<br>시스템 1way 10만 · 4way 14만"),
        ("03", "클린청소", "입주·거주청소 · 광주 서구 화정동", "klin/",
         "사무실 평당 1만 원부터 · 외창 10만 원부터<br>곰팡이·스티커 제거는 추가 옵션"),
        ("04", "우림도배", "도배·장판 · 경기 고양시 일산동구", "woorim/",
         "평수별 합지·실크·장판·데코 시공비<br>14평 77만 ~ 65평 230만 (합지)"),
        ("05", "수정클린 (진단지 판)", "에어컨 청소 · 서울 중랑구 망우동", "sujeong-desk/",
         "문의 새는 곳 진단지 + 값 안내(9,900원~79만 원)<br>예상 견적 범위 · 새는 문의 3가지"),
    ]
    cards = "".join(f"""
    <a class="item" href="{slug}">
      <span class="no">{no}</span>
      <div class="nm">{nm}</div>
      <div class="mt">{mt}</div>
      <div class="px">{px}</div>
      <div class="go">데모 열어보기 <span>→</span></div>
    </a>""" for (no, nm, mt, slug, px) in items)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0C1E31">
<meta name="robots" content="noindex,nofollow">
<title>문의 새는 곳 막는 견적 데스크 · 업체별 맞춤 데모 | 2026-12-05</title>
<meta name="description" content="업체별 공개 단가를 반영한 견적 화면 시범 데모. 문의 새는 곳 진단지와 값 안내(9,900원~79만 원)가 붙은 판이 있습니다.">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>{INDEX_CSS}</style>
</head>
<body>
<div class="shell">
  <div class="head">
    <div class="k">문의 새는 곳 막는 견적 데스크 · 2026-12-05</div>
    <h1>업체별 견적 화면<br>시범 데모 5곳</h1>
    <p>각 업체가 공개한 단가를 그대로 반영해 만든 체험용 화면입니다.<br>업체를 누르면 손님이 보게 될 화면이 열립니다.</p>
  </div>
  <div class="demo">※ 본 화면은 시범 데모입니다. 실제 금액은 현장 확인 후 확정되며, 입력한 손님 정보는 실제 업체로 전송되지 않습니다.</div>
  <div class="grid">{cards}</div>
  <div class="foot">
    <b>각 데모에 들어간 것</b><br>
    · 업체가 공개한 실제 단가표와 대수·평수 할인 규칙<br>
    · 예상 금액 자동 계산(선택할 때마다 바로 반영)<br>
    · 개인정보 수집·이용 동의(목적·항목·보관 기간 안내)<br>
    · 상·하단 시범 데모 표기, 실제 전송 없는 체험 모드<br>
    · 05번에는 <b>문의 새는 곳 진단지</b>(업종 기준 예상 견적 범위 + 새는 문의 3가지)와 <b>값 안내</b>(9,900원 진단 → 199,000원 → 390,000원 → 790,000원 · 월 구독료 없음)<br><br>
    상호별 공개 정보는 각 업체의 블로그·당근 프로필에서 확인한 값입니다. 문의: 원근 님(마케팅 자동화 시스템 · 문의 새는 곳 막는 견적 데스크)
  </div>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    pages = {
        "malgeunsam/index.html": build_malgeunsam,
        "sujeong/index.html": build_sujeong,
        "klin/index.html": build_klin,
        "woorim/index.html": build_woorim,
    }
    for rel, fn in pages.items():
        p = OUT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(fn(), encoding="utf-8")
        print(rel, len(p.read_text(encoding="utf-8")), "chars")
    idx = OUT / "index.html"
    idx.write_text(build_index(), encoding="utf-8")
    print("index.html", len(idx.read_text(encoding='utf-8')), "chars")
