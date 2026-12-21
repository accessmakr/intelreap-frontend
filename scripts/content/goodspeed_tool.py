"""Household speed-needs calculator for 'What Is a Good Internet Speed?' (T2, browser only, no network calls, nothing stored).
Per-activity figures are the published vendor and FCC numbers cited on the page; 'headroom' is the author's judgement and is labelled."""
import html as H, json
ROWS=[('v4k','Video stream, 4K',20,0,'YouTube Help. Netflix says 15; the FCC guide says 25.'),
('v1080','Video stream, 1080p',5,0,'Netflix and YouTube Help.'),
('v720','Video stream, 720p',3,0,'Netflix. YouTube says 2.5.'),
('call1080','Video call, 1080p, one-to-one',3.8,3.8,'Zoom.'),
('call720g','Video call, 720p, group',1.8,2.6,'Zoom.'),
('game','Online multiplayer game',4,0,'FCC speed guide. Upload is not listed.'),
('dl','Large download or game update',10,0,'FCC speed guide, file downloading.'),
('web','Browsing, email or social media, per person',1,0,'FCC speed guide.')]
def rows_html():
    out=''
    for i,l,d,u,s in ROWS:
        out+=f'<tr><td>{H.escape(l)}</td><td><input type="number" class="ir-sn-n" id="ir-sn-{i}" min="0" max="50" step="1" value="0" inputmode="numeric" aria-label="{H.escape(l)}: how many at the same time"></td><td>{d:g}</td><td>{u:g}</td><td class="ir-sn-src">{H.escape(s)}</td></tr>'
    out+='<tr><td>Something else (you enter the speeds)</td><td><input type="number" class="ir-sn-n" id="ir-sn-cn" min="0" max="50" step="1" value="0" inputmode="numeric" aria-label="Something else: how many at the same time"></td><td><input type="number" class="ir-sn-v" id="ir-sn-cd" min="0" step="any" value="0" inputmode="decimal" aria-label="Something else: download Mbps each"></td><td><input type="number" class="ir-sn-v" id="ir-sn-cu" min="0" step="any" value="0" inputmode="decimal" aria-label="Something else: upload Mbps each"></td><td class="ir-sn-src">Your own figure.</td></tr>'
    return out
tool_html=f'''<div class="ir-tool" id="ir-tool"><style>.ir-sn-p{{margin:.2rem 0 .6rem;font-size:.9rem;opacity:.9}}.ir-sn-wrap{{overflow-x:auto}}.ir-sn-tbl{{width:100%;border-collapse:collapse;font-size:.86rem}}.ir-sn-tbl th,.ir-sn-tbl td{{text-align:left;padding:.4rem .45rem;border-bottom:1px solid color-mix(in srgb,currentColor 14%,transparent);vertical-align:middle}}.ir-sn-tbl th{{font-size:.74rem;opacity:.75}}.ir-sn-tbl td:first-child{{min-width:9em}}.ir-sn-tbl input{{width:4.6em;padding:.3rem .35rem;font:inherit;border:1px solid color-mix(in srgb,currentColor 30%,transparent);border-radius:6px;background:transparent;color:inherit}}.ir-sn-src{{font-size:.76rem;opacity:.75;min-width:9em}}.ir-sn-opts{{display:flex;flex-wrap:wrap;gap:.8rem 1.2rem;margin:.7rem 0}}.ir-sn-opts label{{display:flex;flex-direction:column;gap:.2rem;font-size:.82rem}}.ir-sn-opts input,.ir-sn-opts select{{width:7.5em;padding:.3rem .35rem;font:inherit;border:1px solid color-mix(in srgb,currentColor 30%,transparent);border-radius:6px;background:transparent;color:inherit}}.ir-sn-btns{{margin:.6rem 0}}.ir-sn-btns button{{min-width:0!important;white-space:normal;line-height:1.25;margin-right:.5rem}}.ir-sn-out{{margin:.6rem 0 .2rem;font-size:.92rem}}.ir-sn-out p{{margin:.35rem 0}}.ir-sn-err{{color:#d64545;font-weight:600}}</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">Speed needs calculator</span></div>
<p class="ir-sn-p">Enter how many of each activity run at the same time in your home. The calculator adds up the published figures in the table, adds some spare capacity, and compares the result with your plan and a wired speed test if you enter them. It runs in this tab, sends nothing and stores nothing.</p>
<div class="ir-sn-wrap"><table class="ir-sn-tbl"><thead><tr><th>Activity</th><th>At once</th><th>Down, Mbps each</th><th>Up, Mbps each</th><th>Where the figure comes from</th></tr></thead><tbody>{rows_html()}</tbody></table></div>
<div class="ir-sn-opts"><label>Spare capacity<select id="ir-sn-head" aria-label="Spare capacity"><option value="0">None</option><option value="25" selected>25 percent</option><option value="50">50 percent</option></select></label><label>Your plan, download Mbps (optional)<input type="number" id="ir-sn-pd" min="0" step="any" inputmode="decimal"></label><label>Your plan, upload Mbps (optional)<input type="number" id="ir-sn-pu" min="0" step="any" inputmode="decimal"></label><label>Wired test, download Mbps (optional)<input type="number" id="ir-sn-td" min="0" step="any" inputmode="decimal"></label><label>Wired test, upload Mbps (optional)<input type="number" id="ir-sn-tu" min="0" step="any" inputmode="decimal"></label></div>
<div class="ir-sn-btns"><button type="button" class="ir-btn-primary" id="ir-sn-go">Work out my speed</button><button type="button" class="ir-btn-secondary" id="ir-sn-reset">Reset</button></div>
<div class="ir-sn-out" id="ir-sn-out" aria-live="polite"><p>Enter your activities and press the button.</p></div>
<p class="ir-tool-note">Spare capacity is my judgement, not a published figure. The FCC warns that simply adding activity figures can mislead, because of occasional large downloads, larger households and more connected devices, so treat the result as a starting point.</p></div>'''
tool_js='''<script>(function(){var ROWS='''+json.dumps([[i,d,u] for i,_,d,u,_ in ROWS])+''',go=document.getElementById('ir-sn-go'),rs=document.getElementById('ir-sn-reset'),out=document.getElementById('ir-sn-out');if(!go||!rs||!out)return;
function el(i){return document.getElementById(i)}
function num(id,max,whole){var e=el(id);if(!e)return{ok:true,v:0,empty:true};var t=String(e.value).trim();if(t==='')return{ok:true,v:0,empty:true};var v=Number(t);if(!isFinite(v)||v<0||(max!==undefined&&v>max)||(whole&&Math.floor(v)!==v))return{ok:false,v:0};return{ok:true,v:v}}
function f(v){return (Math.round(v*10)/10).toString()}
function say(cls,t){var p=document.createElement('p');if(cls)p.className=cls;p.textContent=t;out.appendChild(p)}
function run(){out.textContent='';var down=0,up=0,any=false,bad=[];
ROWS.forEach(function(r){var n=num('ir-sn-'+r[0],50,true);if(!n.ok){bad.push(r[0]);return}if(n.v>0)any=true;down+=n.v*r[1];up+=n.v*r[2]});
var cn=num('ir-sn-cn',50,true),cd=num('ir-sn-cd',100000),cu=num('ir-sn-cu',100000);if(!cn.ok||!cd.ok||!cu.ok)bad.push('custom');else if(cn.v>0){any=true;down+=cn.v*cd.v;up+=cn.v*cu.v}
var pd=num('ir-sn-pd',1000000),pu=num('ir-sn-pu',1000000),td=num('ir-sn-td',1000000),tu=num('ir-sn-tu',1000000);if(!pd.ok||!pu.ok||!td.ok||!tu.ok)bad.push('plan');
if(bad.length){say('ir-sn-err','Enter whole numbers from 0 to 50 for activities, and zero or positive speeds in Mbps for the other boxes.');return}
if(!any){say('','Enter at least one activity, then press the button.');return}
var h=Number(el('ir-sn-head').value)||0,k=1+h/100,nd=down*k,nu=up*k;
say('','Needed at once: '+f(down)+' Mbps down and '+f(up)+' Mbps up.');
say('','With '+(h?h+' percent':'no')+' spare capacity: '+f(nd)+' Mbps down and '+f(nu)+' Mbps up. Look for a plan of at least '+Math.ceil(nd/5)*5+' Mbps down and '+Math.ceil(nu/5)*5+' Mbps up (rounded up to the next 5).');
if(!pd.empty){var sp=pd.v-nd;say('',sp>=0?'Your plan\\'s download speed covers this with '+f(sp)+' Mbps to spare.':'Your plan\\'s download speed is short of this by '+f(-sp)+' Mbps.')}
if(!pu.empty){var su=pu.v-nu;say('',su>=0?'Your plan\\'s upload speed covers this with '+f(su)+' Mbps to spare.':'Your plan\\'s upload speed is short of this by '+f(-su)+' Mbps.')}
if(!td.empty&&!pd.empty&&pd.v>0){say('','Your wired download test is '+Math.round(td.v/pd.v*100)+' percent of your plan\\'s download speed.')}
if(!td.empty){var st=td.v-nd;say('',st>=0?'Your wired download result covers this need with '+f(st)+' Mbps to spare.':'Your wired download result is short of this need by '+f(-st)+' Mbps.')}
if(!tu.empty){var stu=tu.v-nu;say('',stu>=0?'Your wired upload result covers this need with '+f(stu)+' Mbps to spare.':'Your wired upload result is short of this need by '+f(-stu)+' Mbps.')}}
function reset(){document.querySelectorAll('.ir-sn-n,.ir-sn-v').forEach(function(e){e.value='0'});['ir-sn-pd','ir-sn-pu','ir-sn-td','ir-sn-tu'].forEach(function(i){el(i).value=''});el('ir-sn-head').value='25';out.textContent='';say('','Enter your activities and press the button.')}
go.addEventListener('click',run);rs.addEventListener('click',reset);})();</script>'''
