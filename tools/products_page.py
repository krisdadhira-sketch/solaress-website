# -*- coding: utf-8 -*-
"""www.solaress.org/products : Solar ESS Products price list, admin password only (12 Dec 2026).
Data and PDF are served by netlify/functions/products (never as static files). Page head/style copied
from insurance-admin.html. Also adds a 'Products' item to the admin hub (admin.html). Idempotent.
Run from the repo root:  python3 tools/products_page.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / "insurance-admin.html").read_text(encoding="utf-8")
head = src[:src.index("<main")]
head = re.sub(r"<title>.*?</title>", "<title>Products | Solar ESS (admin)</title>", head, flags=re.S)
EXTRA = """<style>
.pbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0 14px}
.pbar input,.pbar select{font:inherit;padding:9px 11px;border:1.5px solid #DEE3ED;border-radius:10px;background:#fff;color:#0A0E2E}
.pbar input{flex:1;min-width:220px}
table.pl{width:100%;border-collapse:collapse;font-size:13.5px;background:#fff}
table.pl th{background:#1b2a49;color:#fff;text-align:left;padding:8px;position:sticky;top:0}
table.pl td{padding:7px 8px;border-bottom:1px solid #E5E8F0;vertical-align:top}
table.pl tr.cat td{background:#DCE0F2;color:#1b2a49;font-weight:700}
table.pl td.c{font-weight:700;color:#1b2a49;white-space:nowrap}table.pl td.m{font-weight:600}
table.pl td.p{text-align:right;font-weight:700;white-space:nowrap}
.star{color:#4a5bd6}.note{background:#EDEFF8;border-left:3px solid #4a5bd6;padding:10px 14px;margin-top:14px;font-size:13.5px}
</style>
"""
head = head.replace("</head>", EXTRA + "</head>", 1)
BODY = """<main id="main">
<div class="login" id="login" hidden><h2 style="margin-top:0">Solar ESS Products</h2><p class="meta">Admin only · same password as all admin pages.</p><form id="lf"><input type="password" id="pw" placeholder="Admin password" autocomplete="current-password"><button type="submit" style="width:100%">Sign in</button></form><p class="err" id="lerr"></p></div>
<div id="app" hidden>
<h1 style="margin:6px 0 2px">Products</h1><p class="meta" id="rev"></p>
<p class="meta">Code = type - supplier - brand - model/spec · Type: I Inverter · P PV Module · B Battery · C Consumables · <span class="star">*</span> = lowest price among equivalent items.</p>
<div class="pbar"><input id="q" type="search" placeholder="Search code, model or details…"><select id="t"><option value="">All types</option><option value="I">I · Inverter</option><option value="P">P · PV Module</option><option value="B">B · Battery</option><option value="C">C · Consumables</option></select><button type="button" id="dl">Download PDF</button><span class="meta" id="cnt"></span></div>
<table class="pl"><thead><tr><th>Code</th><th>Model</th><th>Details</th><th style="text-align:right">Price (THB)<br>excl. VAT</th></tr></thead><tbody id="tb"></tbody></table>
<div class="note"><b>หมายเหตุ / Remark</b><br>ราคาข้างต้นเป็นราคาที่ไม่รวมภาษีมูลค่าเพิ่ม (VAT) และค่าขนส่ง · ทุกราคาต้องบวกภาษีมูลค่าเพิ่ม 7%<br>All prices above are exclusive of VAT and delivery. All prices are subject to 7% VAT.</div>
</div>
</main>
<script>
(function(){var $=function(i){return document.getElementById(i)},PW='',D=null;try{PW=sessionStorage.getItem('members-admin-pw')||''}catch(e){}
function get(a){return fetch('/api/products?a='+a,{headers:{'x-admin-password':PW}}).then(function(r){if(r.status===401)throw new Error('401');if(!r.ok)throw new Error(r.status);return r})}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(v){return Number(v).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})}
function draw(){var q=$('q').value.trim().toLowerCase(),t=$('t').value,h='',last='',n=0;
D.items.forEach(function(it){if(t&&it.code[0]!==t)return;if(q&&(it.code+' '+it.model+' '+it.detail).toLowerCase().indexOf(q)<0)return;
if(it.cat!==last){h+='<tr class="cat"><td colspan="4">'+esc(it.cat)+'</td></tr>';last=it.cat}n++;
h+='<tr><td class="c">'+esc(it.code)+'</td><td class="m">'+esc(it.model)+(it.star?' <span class="star">*</span>':'')+'</td><td>'+esc(it.detail)+'</td><td class="p">'+fmt(it.price)+'</td></tr>'});
$('tb').innerHTML=h;$('cnt').textContent=n+' of '+D.items.length+' items'}
function load(){get('list').then(function(r){return r.json()}).then(function(j){try{sessionStorage.setItem('members-admin-pw',PW)}catch(e){}D=j;$('rev').textContent=j.rev;$('dl').dataset.name=j.name;draw();$('login').hidden=true;$('app').hidden=false}).catch(function(x){PW='';$('app').hidden=true;$('login').hidden=false;$('lerr').textContent=x.message==='401'?($('pw').value?'Password is not right.':''):x.message})}
$('lf').addEventListener('submit',function(e){e.preventDefault();PW=$('pw').value.trim();if(PW){$('lerr').textContent='Checking…';load()}});
$('q').addEventListener('input',draw);$('t').addEventListener('change',draw);
$('dl').onclick=function(){var b=this;b.textContent='Preparing…';get('pdf').then(function(r){return r.blob()}).then(function(bl){var a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download=b.dataset.name||'products.pdf';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},2000);b.textContent='Download PDF'}).catch(function(){b.textContent='Download PDF'})};
if(PW)load();else $('login').hidden=false;
})();
</script>
</body>
</html>
"""
html = head + BODY
if 'name="robots"' not in html:
    html = html.replace("<head>", '<head><meta name="robots" content="noindex, nofollow">', 1)
(ROOT / "products.html").write_text(html, encoding="utf-8")

# admin hub: menu item, overview tile, page map
adm = (ROOT / "admin.html").read_text(encoding="utf-8")
if 'data-p="products"' not in adm:
    adm = adm.replace('<a href="#plants" data-p="plants">', '<a href="#products" data-p="products">Products (price list)</a><a href="#plants" data-p="plants">', 1)
    adm = adm.replace('<a class="tile" href="#plants">', '<a class="tile" href="#products"><b>Products (price list)</b><span>All products with codes and prices excl. VAT; search and download the PDF. Admin only.</span><em>476 items</em></a><a class="tile" href="#plants">', 1)
    adm = adm.replace('"plants":"/plants-admin.html"', '"products":"/products.html","plants":"/plants-admin.html"', 1)
    (ROOT / "admin.html").write_text(adm, encoding="utf-8")
print("wrote products.html; admin hub has products:", 'data-p="products"' in adm)
