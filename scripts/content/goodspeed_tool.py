"""Speed-needs calculator for 'What Is a Good Internet Speed?' (T2, browser only, no network calls, nothing stored).
Quick mode: tap questions fill the detailed table automatically. Detailed mode: the table, collapsed. Optional plan and speed-test comparison.
Per-activity figures are the published vendor and FCC numbers cited on the page. The question-to-count mapping and the spare-capacity setting are the author's judgement and are labelled."""
import html as H, json
ROWS=[('v4k','Video stream, 4K',20,0),('v1080','Video stream, 1080p',5,0),('v720','Video stream, 720p',3,0),
('call1080','Video call, 1080p, one-to-one',3.8,3.8),('call720g','Video call, 720p, group',1.8,2.6),
('game','Online multiplayer game',4,0),('dl','Large download or game update',10,0),('web','Browsing, email or social media, per person',1,0)]
GROUPS=[('people','How many people use the internet at home?',[('1','1'),('2','2'),('3','3'),('4','4'),('5','5 or more')],'2'),
('streams','How many video streams run at the same time, at most?',[('0','None'),('1','1'),('2','2'),('3','3'),('4','4 or more')],'1'),
('quality','What is the best video quality they use?',[('v720','720p'),('v1080','1080p (HD)'),('v4k','4K')],'v1080'),
('calls','How many video calls at the same time, for work or school?',[('0','None'),('1','1'),('2','2'),('3','3 or more')],'0'),
('games','How many people play online games at the same time?',[('0','None'),('1','1'),('2','2'),('3','3 or more')],'0'),
('dl','Large downloads or game updates at the same time?',[('0','None'),('1','1'),('2','2 or more')],'0')]
def seg_html():
    out=''
    for k,q,opts,d in GROUPS:
        b=''.join(f'<button type="button" data-g="{k}" data-v="{v}" aria-pressed="{"true" if v==d else "false"}">{H.escape(l)}</button>' for v,l in opts)
        out+=f'<div class="ir-sn-q"><p class="ir-sn-ql" id="ir-sn-ql-{k}">{H.escape(q)}</p><div class="ir-sn-seg" role="group" aria-labelledby="ir-sn-ql-{k}">{b}</div></div>'
    return out
def row_html():
    out=''
    for i,l,d,u in ROWS:
        out+=f'<div class="ir-sn-row"><div class="ir-sn-rl"><span>{H.escape(l)}</span><small>{d:g} Mbps down, {u:g} up each</small></div><div class="ir-sn-stp"><button type="button" class="ir-sn-m" data-t="ir-sn-{i}" aria-label="Fewer: {H.escape(l)}">&minus;</button><input type="number" class="ir-sn-n" id="ir-sn-{i}" min="0" max="50" step="1" value="0" inputmode="numeric" aria-label="{H.escape(l)}: how many at the same time"><button type="button" class="ir-sn-p2" data-t="ir-sn-{i}" aria-label="More: {H.escape(l)}">+</button></div></div>'
    out+='<div class="ir-sn-row"><div class="ir-sn-rl"><span>Something else (you enter the speeds)</span><small class="ir-sn-cust"><label>Down, Mbps each <input type="number" class="ir-sn-v" id="ir-sn-cd" min="0" step="any" value="0" inputmode="decimal"></label><label>Up, Mbps each <input type="number" class="ir-sn-v" id="ir-sn-cu" min="0" step="any" value="0" inputmode="decimal"></label></small></div><div class="ir-sn-stp"><button type="button" class="ir-sn-m" data-t="ir-sn-cn" aria-label="Fewer: something else">&minus;</button><input type="number" class="ir-sn-n" id="ir-sn-cn" min="0" max="50" step="1" value="0" inputmode="numeric" aria-label="Something else: how many at the same time"><button type="button" class="ir-sn-p2" data-t="ir-sn-cn" aria-label="More: something else">+</button></div></div>'
    return out
CSS='''.ir-sn-p{margin:.2rem 0 .8rem;font-size:.92rem;opacity:.92}.ir-sn-q{margin:.9rem 0}.ir-sn-ql{margin:0 0 .4rem;font-weight:600;font-size:.92rem}.ir-sn-seg{display:flex;flex-wrap:wrap;gap:.45rem}.ir-sn-seg button{min-width:0!important;min-height:44px;padding:.45rem .9rem;font:inherit;font-size:.9rem;line-height:1.2;color:inherit;background:transparent;border:1.5px solid color-mix(in srgb,currentColor 28%,transparent);border-radius:10px;cursor:pointer}.ir-sn-seg button[aria-pressed="true"]{border-color:#0e7490;background:color-mix(in srgb,#0e7490 18%,transparent);font-weight:700}.ir-sn-out{margin:1rem 0 .4rem;padding:.8rem .9rem;border:1.5px solid color-mix(in srgb,#0e7490 55%,transparent);border-radius:12px;background:color-mix(in srgb,#0e7490 7%,transparent)}.ir-sn-out p{margin:.35rem 0;font-size:.92rem}.ir-sn-out .ir-sn-main{font-size:1.1rem;font-weight:700}.ir-sn-out .ir-sn-small{font-size:.84rem;opacity:.85}.ir-sn-err{color:#d64545;font-weight:600}.ir-sn-more{margin:.8rem 0;border-top:1px solid color-mix(in srgb,currentColor 14%,transparent);padding-top:.4rem}.ir-sn-more summary{cursor:pointer;font-weight:700;font-size:.92rem;padding:.55rem 0}.ir-sn-row{display:flex;align-items:center;justify-content:space-between;gap:.6rem;padding:.55rem 0;border-bottom:1px solid color-mix(in srgb,currentColor 12%,transparent)}.ir-sn-rl{display:flex;flex-direction:column;gap:.15rem;font-size:.9rem;min-width:0}.ir-sn-rl small{font-size:.76rem;opacity:.75}.ir-sn-cust{display:flex;flex-wrap:wrap;gap:.4rem .8rem}.ir-sn-cust label{display:flex;align-items:center;gap:.3rem}.ir-sn-stp{display:flex;align-items:center;gap:.3rem;flex:0 0 auto}.ir-sn-stp button{min-width:0!important;width:40px;height:40px;padding:0;font:inherit;font-size:1.2rem;line-height:1;color:inherit;background:transparent;border:1.5px solid color-mix(in srgb,currentColor 28%,transparent);border-radius:10px;cursor:pointer}.ir-sn-stp input{width:3.2em;text-align:center}.ir-sn-more input[type=number]{padding:.35rem .3rem;font:inherit;border:1px solid color-mix(in srgb,currentColor 30%,transparent);border-radius:8px;background:transparent;color:inherit}.ir-sn-cust input{width:4.6em}.ir-sn-opts{display:flex;flex-direction:column;gap:.7rem;margin:.7rem 0}.ir-sn-opts label{display:flex;flex-direction:column;gap:.25rem;font-size:.86rem}.ir-sn-opts input,.ir-sn-opts select{width:100%;max-width:16em;padding:.4rem .5rem;font:inherit;border:1px solid color-mix(in srgb,currentColor 30%,transparent);border-radius:8px;background:transparent;color:inherit}.ir-sn-help{font-size:.84rem;margin:.4rem 0}.ir-sn-btns{margin:.6rem 0}.ir-sn-btns button{min-width:0!important;white-space:normal;line-height:1.25}'''
tool_html='''<div class="ir-tool" id="ir-tool"><style>@@CSS@@</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">Speed needs calculator</span></div>
<p class="ir-sn-p">Tap an answer to each question. The calculator fills in the rest from published figures and shows the speed you need. It runs in this tab, sends nothing and stores nothing.</p>
@@SEG@@
<div class="ir-sn-out" id="ir-sn-out" aria-live="polite"></div>
<details class="ir-sn-more"><summary>Adjust the details</summary>
<p class="ir-sn-help">These rows are filled in by your answers. Change any of them, or add something that is not listed. The figures come from the sources in the section below, <a href="#activities">How Much Speed Each Activity Needs</a>.</p>
@@ROWS@@
<div class="ir-sn-opts"><label>Spare capacity (my judgement, not a published figure)<select id="ir-sn-head"><option value="0">None</option><option value="25" selected>25 percent</option><option value="50">50 percent</option></select></label></div></details>
<details class="ir-sn-more"><summary>Compare with my plan or a speed test (optional)</summary>
<p class="ir-sn-help">Not sure what your speed is? Test it with a cable plugged into the router, then type the result here. <a href="https://fast.com" target="_blank" rel="noopener noreferrer">Open a speed test</a> (the one Netflix names on its recommended-speeds page). A speed test uses data, so on mobile data it comes out of your allowance.</p>
<div class="ir-sn-opts"><label>Your plan, download Mbps<input type="number" id="ir-sn-pd" min="0" step="any" inputmode="decimal"></label><label>Your plan, upload Mbps<input type="number" id="ir-sn-pu" min="0" step="any" inputmode="decimal"></label><label>Wired test, download Mbps<input type="number" id="ir-sn-td" min="0" step="any" inputmode="decimal"></label><label>Wired test, upload Mbps<input type="number" id="ir-sn-tu" min="0" step="any" inputmode="decimal"></label></div></details>
<div class="ir-sn-btns"><button type="button" class="ir-btn-secondary" id="ir-sn-reset">Reset</button></div>
<p class="ir-tool-note">Which activities each answer adds up is my judgement, for example one video stream at the best quality you chose. The FCC warns that simply adding activity figures can mislead, because of occasional large downloads, larger households and more connected devices, so treat the result as a starting point.</p></div>'''.replace('@@CSS@@',CSS).replace('@@SEG@@',seg_html()).replace('@@ROWS@@',row_html())
tool_js='''<script>(function(){var ROWS='''+json.dumps([[i,d,u] for i,_,d,u in ROWS])+''',DEF={people:"2",streams:"1",quality:"v1080",calls:"0",games:"0",dl:"0"},Q={},out=document.getElementById("ir-sn-out");if(!out)return;
function el(i){return document.getElementById(i)}
function setv(i,v){var e=el(i);if(e)e.value=String(v)}
function num(id,max,whole){var e=el(id);if(!e)return{ok:true,v:0,empty:true};var t=String(e.value).trim();if(t==="")return{ok:true,v:0,empty:true};var v=Number(t);if(!isFinite(v)||v<0||(max!==undefined&&v>max)||(whole&&Math.floor(v)!==v))return{ok:false,v:0};return{ok:true,v:v}}
function f(v){return (Math.round(v*10)/10).toString()}
function say(cls,t){var p=document.createElement("p");if(cls)p.className=cls;p.textContent=t;out.appendChild(p)}
function pressed(g,v){document.querySelectorAll('.ir-sn-seg button[data-g="'+g+'"]').forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-v")===String(v)?"true":"false")})}
function clearPressed(){document.querySelectorAll(".ir-sn-seg button").forEach(function(b){b.setAttribute("aria-pressed","false")})}
function anyPressed(){return document.querySelectorAll(".ir-sn-seg button[aria-pressed=true]").length>0}
function fill(){ROWS.forEach(function(r){setv("ir-sn-"+r[0],0)});setv("ir-sn-cn",0);setv("ir-sn-cd",0);setv("ir-sn-cu",0);
setv("ir-sn-web",Q.people);setv("ir-sn-"+Q.quality,Q.streams);setv("ir-sn-call1080",Q.calls);setv("ir-sn-game",Q.games);setv("ir-sn-dl",Q.dl)}
function run(manual){out.textContent="";var down=0,up=0,any=false,bad=false;
ROWS.forEach(function(r){var n=num("ir-sn-"+r[0],50,true);if(!n.ok){bad=true;return}if(n.v>0)any=true;down+=n.v*r[1];up+=n.v*r[2]});
var cn=num("ir-sn-cn",50,true),cd=num("ir-sn-cd",100000),cu=num("ir-sn-cu",100000);if(!cn.ok||!cd.ok||!cu.ok)bad=true;else if(cn.v>0){any=true;down+=cn.v*cd.v;up+=cn.v*cu.v}
var pd=num("ir-sn-pd",1000000),pu=num("ir-sn-pu",1000000),td=num("ir-sn-td",1000000),tu=num("ir-sn-tu",1000000);if(!pd.ok||!pu.ok||!td.ok||!tu.ok)bad=true;
if(bad){say("ir-sn-err","Enter whole numbers from 0 to 50 for activities, and zero or positive speeds in Mbps for the other boxes.");return}
if(!any){say("","Choose at least one activity, or tap an answer above.");return}
var h=Number(el("ir-sn-head").value)||0,k=1+h/100,nd=down*k,nu=up*k;
say("ir-sn-main","You need about "+Math.ceil(nd/5)*5+" Mbps down"+(nu>0?" and "+Math.ceil(nu/5)*5+" Mbps up.":". No activity here has a listed upload need."));
say("ir-sn-small",(manual?"Based on your detailed entries: ":"Based on your answers: ")+f(down)+" Mbps down and "+f(up)+" Mbps up at once, plus "+(h?h+" percent":"no")+" spare capacity, rounded up to the next 5.");
if(!pd.empty){var sp=pd.v-nd;say("",sp>=0?"Your plan download speed covers this with "+f(sp)+" Mbps to spare.":"Your plan download speed is short of this by "+f(-sp)+" Mbps.")}
if(!pu.empty&&nu>0){var su=pu.v-nu;say("",su>=0?"Your plan upload speed covers this with "+f(su)+" Mbps to spare.":"Your plan upload speed is short of this by "+f(-su)+" Mbps.")}
if(!td.empty&&!pd.empty&&pd.v>0){say("","Your wired download test is "+Math.round(td.v/pd.v*100)+" percent of your plan download speed.")}
if(!td.empty){var st=td.v-nd;say("",st>=0?"Your wired download result covers this need with "+f(st)+" Mbps to spare.":"Your wired download result is short of this need by "+f(-st)+" Mbps.")}
if(!tu.empty&&nu>0){var stu=tu.v-nu;say("",stu>=0?"Your wired upload result covers this need with "+f(stu)+" Mbps to spare.":"Your wired upload result is short of this need by "+f(-stu)+" Mbps.")}}
function quick(){fill();run(false)}
function reset(){for(var k in DEF){Q[k]=DEF[k];pressed(k,DEF[k])}["ir-sn-pd","ir-sn-pu","ir-sn-td","ir-sn-tu"].forEach(function(i){setv(i,"")});el("ir-sn-head").value="25";quick()}
document.querySelectorAll(".ir-sn-seg button").forEach(function(b){b.addEventListener("click",function(){var g=b.getAttribute("data-g"),v=b.getAttribute("data-v");if(!anyPressed()){for(var k in DEF){Q[k]=DEF[k];pressed(k,DEF[k])}}Q[g]=v;pressed(g,v);quick()})});
document.querySelectorAll(".ir-sn-stp button").forEach(function(b){b.addEventListener("click",function(){var e=el(b.getAttribute("data-t"));var v=Number(e.value)||0;v=b.classList.contains("ir-sn-m")?Math.max(0,v-1):Math.min(50,v+1);e.value=String(v);clearPressed();run(true)})});
document.querySelectorAll(".ir-sn-more input,.ir-sn-more select").forEach(function(e){function h(){if(e.classList.contains("ir-sn-n")||e.classList.contains("ir-sn-v"))clearPressed();run(!anyPressed())}e.addEventListener("input",h);e.addEventListener("change",h)});
el("ir-sn-reset").addEventListener("click",reset);reset();})();</script>'''
