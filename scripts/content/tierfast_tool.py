"""Speed tier explorer for 'Is 300 Mbps Fast?' (T2, browser only, tap-only, no network calls, nothing stored).
Capacities are arithmetic from the per-activity figures cited on the page: 4K video 20 Mbps (YouTube; Netflix says 15), 1080p video 5 (Netflix, YouTube),
1080p one-to-one video call 3.8 up and down (Zoom), online multiplayer 4 (FCC speed guide). Python mirrors the JS so the page table and the tool agree."""
import html as H, json, math
def rnd1(x): return math.floor(x*10+0.5)/10
def fn(x):
    v=rnd1(x); return ('%d'%v) if v==int(v) else ('%.1f'%v)
def pl(v,u): return u if v==1 else u+'s'
def ft(s):
    if s<1: return 'less than a second'
    if s<60:
        v=math.floor(s+0.5); return f'{v} {pl(v,"second")}'
    if s<3600:
        m=s/60
        if m<10:
            v=rnd1(m); return f'{fn(v)} {pl(v,"minute")}'
        v=math.floor(m+0.5); return f'{v} {pl(v,"minute")}'
    if s<86400:
        v=rnd1(s/3600); return f'{fn(v)} {pl(v,"hour")}'
    v=rnd1(s/86400); return f'{fn(v)} {pl(v,"day")}'
def calc(d,u):
    return dict(mbs=(fn(d/8*1000)+' KB/s') if d<1 else (fn(d/8)+' MB/s'),k4=math.floor(d/20+1e-9),k1080=math.floor(d/5+1e-9),calls=math.floor(min(d,u)/3.8+1e-9),games=math.floor(d/4+1e-9),t5=ft(40000/d),t100=ft(800000/d),
        fcc=('Yes' if d>=100 and u>=20 else ('Download yes, upload no' if d>=100 else 'No, download is below 100 Mbps')))
DL=[('0.128','128 kbps'),('0.256','256 kbps'),('25','25'),('50','50'),('100','100'),('150','150'),('200','200'),('250','250'),('300','300'),('500','500'),('1000','1 Gig (1,000)')]
UP=[('1','1'),('5','5'),('10','10'),('20','20'),('50','50'),('100','100'),('same','Same as download')]
def seg(key,label,opts,default):
    b=''.join(f'<button type="button" data-g="{key}" data-v="{v}" aria-pressed="{"true" if v==default else "false"}">{H.escape(l)}</button>' for v,l in opts)
    return f'<div class="ir-ts-q"><p class="ir-ts-ql" id="ir-ts-ql-{key}">{H.escape(label)}</p><div class="ir-ts-seg" role="group" aria-labelledby="ir-ts-ql-{key}">{b}</div></div>'
CSS='''.ir-ts-p{margin:.2rem 0 .8rem;font-size:.92rem;opacity:.92}.ir-ts-q{margin:.9rem 0}.ir-ts-ql{margin:0 0 .4rem;font-weight:600;font-size:.92rem}.ir-ts-seg{display:flex;flex-wrap:wrap;gap:.45rem}.ir-ts-seg button{min-width:0!important;min-height:44px;padding:.45rem .85rem;font:inherit;font-size:.9rem;line-height:1.2;color:inherit;background:transparent;border:1.5px solid color-mix(in srgb,currentColor 28%,transparent);border-radius:10px;cursor:pointer}.ir-ts-seg button[aria-pressed="true"]{border-color:#0e7490;background:color-mix(in srgb,#0e7490 18%,transparent);font-weight:700}.ir-ts-wrap{overflow-x:auto;margin:1rem 0 .4rem}.ir-ts-tbl{width:100%;border-collapse:collapse;font-size:.88rem}.ir-ts-tbl th,.ir-ts-tbl td{text-align:left;padding:.5rem .5rem;border-bottom:1px solid color-mix(in srgb,currentColor 14%,transparent);vertical-align:top}.ir-ts-tbl th{font-size:.76rem;opacity:.8}.ir-ts-tbl td:first-child{min-width:9em}.ir-ts-tbl td.ir-ts-b{font-weight:700}.ir-ts-notes p{margin:.4rem 0;font-size:.88rem}.ir-ts-btns{margin:.6rem 0}.ir-ts-btns button{min-width:0!important;white-space:normal;line-height:1.25}'''
tool_html='''<div class="ir-tool" id="ir-tool"><style>@@CSS@@</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">Speed tier explorer</span></div>
<p class="ir-ts-p">Tap a download speed, and an upload speed if you know it, to see what that speed gets you. Tap a second speed to compare the two. Nothing to type. A web page cannot detect your plan or measure your connection, so to find your real speed see <a href="/learn/what-is-a-good-internet-speed">What Is a Good Internet Speed?</a>. This runs in your browser, sends nothing and stores nothing.</p>
@@SEG@@
<div class="ir-ts-wrap"><table class="ir-ts-tbl" id="ir-ts-tbl"></table></div>
<div class="ir-ts-notes" id="ir-ts-notes" aria-live="polite"></div>
<div class="ir-ts-btns"><button type="button" class="ir-btn-secondary" id="ir-ts-reset">Reset</button></div>
<p class="ir-tool-note">Counts are arithmetic from the published per-activity figures in the table below, not a measurement. They assume the whole connection goes to that one activity, so real households split it between everything running at once.</p></div>'''.replace('@@CSS@@',CSS).replace('@@SEG@@',seg('dl','Download speed, Mbps',DL,'300')+seg('up','Upload speed, Mbps',UP,'20')+seg('cmp','Compare with another speed (optional)',[('none','None')]+DL,'none'))
tool_js='''<script>(function(){var tbl=document.getElementById("ir-ts-tbl"),notes=document.getElementById("ir-ts-notes");if(!tbl||!notes)return;var S={dl:"300",up:"20",cmp:"none"};
function rnd1(x){return Math.floor(x*10+0.5)/10}
function fn(x){var v=rnd1(x);return v===Math.floor(v)?String(v):v.toFixed(1)}
function pl(v,u){return v===1?u:u+"s"}
function ft(s){if(s<1)return "less than a second";if(s<60){var v=Math.floor(s+0.5);return v+" "+pl(v,"second")}if(s<3600){var m=s/60;if(m<10){var a=rnd1(m);return fn(a)+" "+pl(a,"minute")}var b=Math.floor(m+0.5);return b+" "+pl(b,"minute")}if(s<86400){var h=rnd1(s/3600);return fn(h)+" "+pl(h,"hour")}var d=rnd1(s/86400);return fn(d)+" "+pl(d,"day")}
function calc(d,u){return{mbs:d<1?fn(d/8*1000)+" KB/s":fn(d/8)+" MB/s",k4:Math.floor(d/20+1e-9),k1080:Math.floor(d/5+1e-9),calls:Math.floor(Math.min(d,u)/3.8+1e-9),games:Math.floor(d/4+1e-9),t5:ft(40000/d),t100:ft(800000/d),fcc:(d>=100&&u>=20)?"Yes":(d>=100?"Download yes, upload no":"No, download is below 100 Mbps")}}
function lab(d,u){var dd=d<1?Math.round(d*1000)+" kbps":fn(d)+" Mbps";return dd+" down, "+fn(u)+" Mbps up"}
function pick(i){var d=Number(S[i]);var u=S.up==="same"?d:Number(S.up);return{d:d,u:u}}
function td(t,cls){var e=document.createElement("td");if(cls)e.className=cls;e.textContent=t;return e}
function th(t){var e=document.createElement("th");e.textContent=t;return e}
function render(){tbl.textContent="";var A=pick("dl"),R=[A],C=null;if(S.cmp!=="none"){var d2=Number(S.cmp);C={d:d2,u:S.up==="same"?d2:Number(S.up)};R.push(C)}
var hr=document.createElement("tr");hr.appendChild(th("What it gets you"));R.forEach(function(r,i){hr.appendChild(th(i===0?"Your speed":"Compared"))});var thd=document.createElement("thead");thd.appendChild(hr);tbl.appendChild(thd);
var rows=[["Speed",function(c,r){return lab(r.d,r.u)}],["At best, file speed",function(c){return c.mbs}],["4K streams at once, 20 Mbps each",function(c){return String(c.k4)}],["1080p streams at once, 5 Mbps each",function(c){return String(c.k1080)}],["1080p video calls at once, 3.8 Mbps each way",function(c){return String(c.calls)}],["Online multiplayer players at once, 4 Mbps each",function(c){return String(c.games)}],["Time to download 5 GB",function(c){return c.t5}],["Time to download 100 GB",function(c){return c.t100}],["Meets the FCC 100/20 benchmark?",function(c){return c.fcc}]];
var tb=document.createElement("tbody");rows.forEach(function(row){var tr=document.createElement("tr");tr.appendChild(td(row[0]));R.forEach(function(r){tr.appendChild(td(row[1](calc(r.d,r.u),r),"ir-ts-b"))});tb.appendChild(tr)});tbl.appendChild(tb);
notes.textContent="";function note(t){var p=document.createElement("p");p.textContent=t;notes.appendChild(p)}
var anyBig=R.some(function(r){return r.d>150}),anyTiny=R.some(function(r){return r.d<1}),anyCall=R.some(function(r){return r.d>=3.8&&Math.floor(Math.min(r.d,r.u)/3.8+1e-9)===0});
if(anyBig)note("Over Wi-Fi a device must support the speed itself. TP-Link lists 150 Mbps as the top rate of a one-stream Wi-Fi 4 device and says real Wi-Fi speed is typically 75 percent or less of the rate, so an older device may never reach a plan this fast.");
if(R.some(function(r){return r.d<0.7}))note("That is below the 0.7 Mbps YouTube lists for its lowest video quality, 360p.");
if(anyTiny)note("That is also below the 1 Mbps the FCC speed guide lists for browsing and email, so even basic use would be slow.");
if(anyCall)note("The upload speed is too low for a 1080p video call, which needs 3.8 Mbps each way according to Zoom.")}
document.querySelectorAll(".ir-ts-seg button").forEach(function(b){b.addEventListener("click",function(){var g=b.getAttribute("data-g"),v=b.getAttribute("data-v");S[g]=v;document.querySelectorAll('.ir-ts-seg button[data-g="'+g+'"]').forEach(function(x){x.setAttribute("aria-pressed",x.getAttribute("data-v")===v?"true":"false")});render()})});
document.getElementById("ir-ts-reset").addEventListener("click",function(){S={dl:"300",up:"20",cmp:"none"};document.querySelectorAll(".ir-ts-seg button").forEach(function(x){var g=x.getAttribute("data-g");x.setAttribute("aria-pressed",x.getAttribute("data-v")===S[g]?"true":"false")});render()});render();})();</script>'''
