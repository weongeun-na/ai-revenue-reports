# -*- coding: utf-8 -*-
"""수정클린 맞춤 데모 + '문의 새는 곳 진단지' + 값 안내(4칸) 판 (2026-12-05)

기존 sujeong/index.html(라이브)은 그대로 두고, 새 주소에 별도 판을 만든다.
  quote-demo/sujeong-desk/index.html
실행: python3 _build_desk.py
"""
import importlib.util, json, pathlib

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("qb", HERE / "_build.py")
qb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qb)

BIZ = qb.PAGE_BIZ["sujeong"]          # 수정클린
BRAND = "문의 새는 곳 막는 견적 데스크"   # 서비스 이름 (AI 빼기)

UNITS = [
    ("wall",  "벽걸이 에어컨",      80000),
    ("stand", "스탠드 에어컨",     130000),
    ("two",   "벽걸이+스탠드 2in1", 180000),
    ("way1",  "시스템 1way",       100000),
    ("way4",  "시스템 4way",       140000),
]

# 업종 기준 예상 견적 범위 — 위 공개 단가의 합계 그대로
SCEN = [
    ("원룸·오피스텔 · 벽걸이 1대",       80000),
    ("투룸 · 벽걸이 2대",             160000),
    ("거실 스탠드 + 방 벽걸이 1대",     210000),
    ("방 3개 벽걸이 + 거실 스탠드",     370000),
    ("시스템 4way 3대",             420000),
]

# 새는 문의 3가지 — 체크했을 때 '이 화면이 막는 법'
LEAKS = [
    ("leak1", "현장에 있을 때 걸려온 전화를 못 받는다",
     "부부가 직접 방문해 청소하는 동안에는 전화를 못 받습니다. 그 사이 손님은 다른 가게에 견적을 넣습니다.",
     "화면에 남긴 번호는 순서대로 문자로 안내 — 전화를 못 받아도 문의는 남습니다."),
    ("leak2", "&ldquo;얼마예요?&rdquo; 한마디만 묻고 끊는다",
     "금액을 바로 못 대면 손님은 다음 가게로 넘어갑니다.",
     "기종·대수만 누르면 금액이 바로 나옵니다. 전화 없이도 견적이 남습니다."),
    ("leak3", "견적을 보낸 뒤 다시 연락하지 않는다",
     "바쁘면 견적 보낸 손님에게 다시 연락할 때를 놓칩니다.",
     "바로 보낼 답장 문구를 미리 넣어 드립니다. 사장님은 버튼 한 번만 누르시면 됩니다."),
]

TIERS = [
    ("진단", "9,900원", "계약하시면 이 9,900원은 값에서 그대로 빼드립니다.",
     ["업종·기종 넣은 예상 견적 범위", "지금 새는 문의 3가지 짚어 드리기", "화면 시안 1장"], False),
    ("기본", "199,000원", "입주청소·학원·이사처럼 한 건 금액이 낮은 곳",
     ["화면 1개 + 문자로 바로 상담", "무료 인터넷 주소 + 14일 동안 수정"], False),
    ("표준", "390,000원", "에어컨·도배·인테리어처럼 한 건 금액이 큰 곳",
     ["기본에 들어 있던 것 전부", "카톡 상담 연결 + 네이버 플레이스·인스타 프로필 링크", "사장님 단가표 그대로 반영"], True),
    ("관리", "790,000원", "문의가 많은 곳",
     ["표준에 들어 있던 것 전부", "설치 후 90일 동안 점검 2회", "업종 1개 더 + 한 달에 1번 개선"], False),
]

EXTRA_CSS = r"""
/* ── 사장님 안내(진단지·값 안내) ── */
.owner{margin-top:34px;border-top:2px dashed var(--line);padding-top:16px}
.owner .otag{display:inline-block;font-size:11px;font-weight:800;color:#fff;background:var(--deep);border-radius:7px;padding:3px 8px;margin-right:5px;vertical-align:2px}
.owner .owho{font-size:11.5px;font-weight:700;color:var(--sub);vertical-align:2px}
.owner h2{font-size:21px;font-weight:800;letter-spacing:-.02em;margin-top:12px;line-height:1.35}
.owner .ol{font-size:13px;color:var(--sub);margin-top:7px;line-height:1.65}
.owner .ojump{display:block;margin-top:10px;font-size:12px;font-weight:800;color:var(--accent)}
.dbox{margin-top:12px;overflow:hidden}
.dbox .dh{padding:13px 14px 0}
.dbox .dh h3{font-size:15px;font-weight:800;letter-spacing:-.02em}
.dbox .dh p{font-size:12px;color:var(--sub);margin-top:5px;line-height:1.6}
.dbox table.prices{margin-top:11px}
.dlive{margin:11px 12px 12px;background:#F2F7FC;border:1px solid #E1EAF3;border-radius:11px;padding:10px 11px;font-size:13px;line-height:1.6;color:#2B3B4D}
.dlive b{color:var(--accent);font-weight:800}
.leak{padding:13px 14px;border-bottom:1px solid var(--line);display:flex;gap:10px;align-items:flex-start;cursor:pointer}
.leak:last-of-type{border-bottom:0}
.leak input{appearance:none;-webkit-appearance:none;width:22px;height:22px;border:1.5px solid #C3D0DE;border-radius:6px;margin:1px 0 0;flex:0 0 auto;background:#fff;position:relative}
.leak input:checked{background:var(--deep);border-color:var(--deep)}
.leak input:checked::after{content:"";position:absolute;left:6.5px;top:3px;width:6px;height:11px;border:2px solid #fff;border-top:0;border-left:0;transform:rotate(42deg)}
.leak .t{min-width:0}
.leak .t b{display:block;font-size:13.5px;font-weight:700;line-height:1.45}
.leak .t span{display:block;font-size:11.5px;color:var(--sub);margin-top:3px;line-height:1.55}
.leak .t em{display:block;font-style:normal;font-size:11.5px;font-weight:700;color:var(--accent);margin-top:6px;line-height:1.5;background:var(--accent-soft);border-radius:8px;padding:7px 9px}
.dres{margin:0 12px 12px;background:var(--deep);color:#fff;border-radius:14px;padding:13px 14px;box-shadow:0 10px 22px rgba(12,30,50,.16)}
.dres .n{font-size:11.5px;font-weight:700;opacity:.75}
.dres .big{font-size:19px;font-weight:800;letter-spacing:-.02em;margin-top:4px;line-height:1.35}
.dres .big b{color:#FFD37A}
.dres ul{list-style:none;margin:10px 0 0;padding:10px 0 0;border-top:1px solid rgba(255,255,255,.16)}
.dres li{font-size:12px;line-height:1.55;padding:3px 0 3px 14px;position:relative;opacity:.95}
.dres li::before{content:"→";position:absolute;left:0;opacity:.7}
.dres .cap{font-size:10.5px;opacity:.66;margin-top:9px;line-height:1.55}
.tier{padding:13px 14px;border-bottom:1px solid var(--line)}
.tier:last-of-type{border-bottom:0}
.tier .tr{display:flex;align-items:baseline;justify-content:space-between;gap:10px}
.tier .tn{font-size:15px;font-weight:800;letter-spacing:-.01em}
.tier .tn i{font-style:normal;font-size:10.5px;font-weight:800;color:#7A5300;background:#FFF6DC;border:1px solid #F0DCA4;border-radius:99px;padding:2px 7px;margin-left:6px;vertical-align:2px}
.tier .tp{font-size:16.5px;font-weight:800;color:var(--accent);white-space:nowrap;font-variant-numeric:tabular-nums}
.tier .tw{font-size:11.5px;color:var(--sub);margin-top:4px;line-height:1.55}
.tier .tl{list-style:none;margin:7px 0 0;padding:0}
.tier .tl li{font-size:12px;color:#3C4E61;line-height:1.55;padding-left:11px;position:relative}
.tier .tl li::before{content:"·";position:absolute;left:2px;color:var(--accent);font-weight:800}
.pfoot{padding:11px 14px 13px;background:#F7FAFD;border-top:1px solid var(--line);border-radius:0 0 16px 16px}
.pfoot p{font-size:11.5px;color:#3C4E61;line-height:1.6}
.pfoot p b{color:var(--deep)}
.badge-free{display:inline-block;font-size:11px;font-weight:800;color:#1D7A3D;background:#E8F6EC;border:1px solid #C9E8D3;border-radius:99px;padding:3px 9px;margin-top:9px}
.madeby{margin-top:14px;font-size:11px;color:var(--sub);line-height:1.65}
.madeby b{color:#2B3B4D}
"""

qb.BASE_CSS = qb.BASE_CSS + EXTRA_CSS

rows = "".join(
    f"""<tr><td>{n}</td><td class="num">{qb.won(p)}원</td></tr>""" for (k, n, p) in UNITS
)
picks = "".join(
    f"""
      <div class="pick" data-k="{k}">
        <div class="nm"><b>{n}</b><span data-sub="{k}">대당 {qb.won(p)}원</span></div>
        <div class="stepper">
          <button type="button" data-act="minus" data-k="{k}" aria-label="{n} 줄이기">−</button>
          <span class="val" id="q_{k}">0</span>
          <button type="button" data-act="plus" data-k="{k}" aria-label="{n} 늘리기">+</button>
        </div>
      </div>"""
    for (k, n, p) in UNITS
)
scen_rows = "".join(
    f"""<tr><td>{label}</td><td class="num">{qb.won(amt)}원</td></tr>""" for (label, amt) in SCEN
)
leak_html = "".join(
    f"""
        <label class="leak" for="{lid}">
          <input type="checkbox" id="{lid}">
          <span class="t"><b>{title}</b><span>{desc}</span><em>막는 법 · {how}</em></span>
        </label>"""
    for (lid, title, desc, how) in LEAKS
)
tier_html = "".join(
    f"""
        <div class="tier">
          <div class="tr"><span class="tn">{name}{'<i>에어컨 청소는 여기</i>' if rec else ''}</span><span class="tp">{price}</span></div>
          <div class="tw">{who}</div>
          <ul class="tl">{''.join(f'<li>{x}</li>' for x in gets)}</ul>
        </div>"""
    for (name, price, who, gets, rec) in TIERS
)

body = f"""
    <div class="hero">
      <h1>기종과 대수만 고르면<br>예상 금액이 바로 나옵니다</h1>
      <p>서울 중랑구 망우동에서 부부가 직접 방문해 에어컨을 분해세척하는 {BIZ}입니다. 기종별 단가가 정해져 있어 미리 금액을 확인하실 수 있습니다.</p>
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
    {qb.FORM_BLOCK}

    <section id="diag">
      <div class="owner">
        <div><span class="otag">사장님께</span><span class="owho">여기부터는 사장님께 보여드리는 안내입니다 · 손님 화면에서는 빠집니다</span></div>
        <h2>문의 새는 곳 진단지</h2>
        <p class="ol">위 화면을 가게 인터넷 주소에 그대로 달아 두면, 전화를 못 받는 사이에도 손님이 견적을 남깁니다. 내 가게에서 지금 새고 있는 곳이 몇 곳인지 체크해 보세요.</p>
      </div>

      <div class="card dbox">
        <div class="dh">
          <h3>① 업종 기준 예상 견적 범위</h3>
          <p>{BIZ}이 공개한 단가 그대로입니다. 손님은 고르는 즉시 금액을 보고, 그 화면에서 바로 상담을 남깁니다.</p>
        </div>
        <table class="prices">
          <thead><tr><th>손님 집 상태</th><th style="text-align:right">예상 금액</th></tr></thead>
          <tbody>{scen_rows}</tbody>
        </table>
        <div class="dlive">지금 위에서 고르신 조합 · <b id="diagNow">아직 고르지 않았습니다</b></div>
      </div>

      <div class="card dbox">
        <div class="dh">
          <h3>② 지금 놓치고 있는 문의 3가지</h3>
          <p>해당되는 곳을 눌러 보세요. 막는 방법과 한 달에 새는 금액을 바로 보여 드립니다.</p>
        </div>
        {leak_html}
        <div class="dres">
          <div class="n">새는 곳 <b id="leakCount">0</b>곳 / 3곳</div>
          <div class="big">한 달에 새는 견적 <b id="leakMoney">0원</b></div>
          <ul id="leakHow"><li>해당되는 곳을 눌러 주세요.</li></ul>
          <div class="cap">체크한 곳마다 한 달에 견적 1건이 샌다고 보고 계산한 예시입니다. 1건 값은 위에서 고르신 조합의 예상 금액(고르지 않으셨으면 벽걸이 1대 값 <span id="leakUnit">80,000원</span>)을 씁니다.</div>
        </div>
      </div>

      <div class="card dbox">
        <div class="dh">
          <h3>③ 값 안내</h3>
          <p>화면을 만들고, 사장님 가게 주소에 달고, 14일 동안 고쳐 드립니다.</p>
          <span class="badge-free">월 구독료 없음 · 한 번 결제하면 계속</span>
        </div>
        {tier_html}
        <div class="pfoot">
          <p><b>· 계약 전에 무료 데모를 먼저 보십니다.</b> 마음에 안 드시면 계약하지 않으셔도 됩니다.</p>
          <p>· 진단 9,900원은 계약하시면 값에서 그대로 빼드립니다(진단만 받으셔도 됩니다).</p>
          <p>· 인터넷 주소(무료 주소)는 계속 무료입니다.</p>
        </div>
      </div>

      <div class="madeby">만든 곳 · 마케팅 자동화 시스템<br><b style="font-size:12px">{BRAND}</b><br>이 화면은 {BIZ} 사장님께 보여드리기 위해 공개 단가로 만든 시안입니다.</div>
    </section>
    """

js = """
var U = """ + json.dumps([{"k": k, "n": n, "p": p} for (k, n, p) in UNITS], ensure_ascii=False) + """;
var Q = {}; U.forEach(function(u){Q[u.k]=0});
var LEAK = """ + json.dumps([{"id": lid, "how": how} for (lid, t, d, how) in LEAKS], ensure_ascii=False) + """;
var DEFAULT_UNIT = 80000;
function breakdown(){
  var lines=[], total=0;
  U.forEach(function(u){var q=Q[u.k];if(!q)return;var amt=u.p*q;total+=amt;
    lines.push('<li><span>'+u.n+' × '+q+'대</span><b>'+won(amt)+'원</b></li>');});
  if($('#optExtra').checked) lines.push('<li><span>실외기·배관 청소</span><b>현장 확인</b></li>');
  return {lines:lines,total:total};
}
function pickedText(){
  var parts=[];
  U.forEach(function(u){if(Q[u.k])parts.push(u.n+' '+Q[u.k]+'대');});
  return parts.join(' + ');
}
function renderDiag(){
  var r=breakdown(), txt=pickedText();
  $('#diagNow').textContent = txt ? (txt+' → '+won(r.total)+'원') : '아직 고르지 않았습니다 (위에서 고르면 바로 바뀝니다)';
  var unit = r.total>0 ? r.total : DEFAULT_UNIT;
  var n=0, hows=[];
  LEAK.forEach(function(l){ if($('#'+l.id).checked){n++; hows.push(l.how);} });
  $('#leakCount').textContent=n;
  $('#leakMoney').textContent=won(n*unit)+'원';
  $('#leakUnit').textContent=won(DEFAULT_UNIT)+'원';
  $('#leakHow').innerHTML = n
    ? hows.map(function(h){return '<li>'+h+'</li>';}).join('')
    : '<li>해당되는 곳을 눌러 주세요.</li>';
}
function render(){
  var r=breakdown();
  U.forEach(function(u){$('#q_'+u.k).textContent=Q[u.k];});
  $('#tot').innerHTML=won(r.total)+'<em>원</em>';
  $('#barAmt').textContent=won(r.total)+'원';
  $('#brk').innerHTML=r.lines.join('');
  renderDiag();
}
document.querySelectorAll('.stepper button').forEach(function(b){
  b.addEventListener('click',function(){var k=b.dataset.k,act=b.dataset.act;
    Q[k]=Math.max(0,Math.min(12,Q[k]+(act==='plus'?1:-1)));render();});
});
$('#optExtra').addEventListener('change',render);
LEAK.forEach(function(l){$('#'+l.id).addEventListener('change',renderDiag);});
render();
window.__summary=function(){
  var r=breakdown(),out=['· 예상 금액: '+won(r.total)+'원 (현장 확인 후 확정)','','[선택 내역]'];
  U.forEach(function(u){if(Q[u.k])out.push('- '+u.n+' '+Q[u.k]+'대');});
  if($('#optExtra').checked)out.push('- 실외기·배관 청소 (현장 확인)');
  if(!r.lines.length)out.push('- 아직 기종을 선택하지 않았습니다.');
  return out.join('\\n');
};
""" + qb.form_js(BIZ, "")

html = qb.page(
    slug="sujeong-desk",
    title=f"에어컨 청소 예상 견적 · {BRAND} | {BIZ} (서울 중랑)",
    desc="기종과 대수만 고르면 예상 금액이 바로 나오는 수정클린 화면 시안입니다. 사장님께 보여드리는 문의 새는 곳 진단지와 값 안내가 함께 들어 있습니다.",
    deep="#17283F", accent="#1F5FA8", accent_soft="#E8F0FA", bg="#F4F7FB", line="#DFE7F1",
    biz=BIZ, region="서울 중랑구 망우동 · 에어컨 청소",
    body=body, js=js,
    price_notes="공개 단가: 벽걸이 8만 · 스탠드 13만 · 2in1 18만 · 시스템 1way 10만 · 4way 14만",
)

# 상단 띠 문구 교체(사장님 안내 위치 안내)
html = html.replace(
    '<span><b>본 화면은 시범 데모입니다.</b> 실제 금액은 현장 확인 후 확정됩니다.</span>',
    '<span><b>본 화면은 시범 데모입니다.</b> 실제 금액은 현장 확인 후 확정됩니다.<br>'
    f'맨 아래 <b>「문의 새는 곳 진단지」</b>에서 사장님 안내(진단·값)를 보실 수 있습니다.</span>'
)
# 사장님 대신 '사장님 안내'라는 이름으로 서비스명 노출
html = html.replace(
    '<div class="dd">※ 본 화면은 시범 데모입니다.',
    f'<div class="madeby2" style="margin:10px 0 8px;color:#2B3B4D"><b>{BRAND}</b> · 마케팅 자동화 시스템</div>\n    <div class="dd">※ 본 화면은 시범 데모입니다.'
)

out = HERE / "sujeong-desk" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print(out, len(html), "chars")
