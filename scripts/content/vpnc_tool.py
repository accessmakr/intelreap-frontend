"""VPN gateway sizing calculator for 'What Is a VPN Concentrator?'. Arithmetic only: no network calls, nothing measured or stored."""
tool_html=r'''<div class="ir-tool" id="ir-tool"><style>.ir-sz-h{margin:.2rem 0 .3rem;font-weight:700}.ir-sz-p{margin:.2rem 0 .7rem;font-size:.9rem;opacity:.9}.ir-sz-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:.7rem}.ir-sz-grid label{display:block;font-size:.82rem;opacity:.85;margin-bottom:.2rem}.ir-sz-grid input{width:100%;box-sizing:border-box;font:inherit;padding:.5rem .6rem;border-radius:8px;border:1px solid color-mix(in srgb,currentColor 30%,transparent);background:transparent;color:inherit}.ir-sz-sub{margin:.9rem 0 .4rem;font-weight:600;font-size:.9rem}.ir-sz-out{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.6rem;margin-top:.9rem}.ir-sz-out div{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:8px;padding:.55rem .75rem}.ir-sz-out b{display:block;font-size:1.15rem}.ir-sz-out span{font-size:.75rem;opacity:.7}.ir-sz-msg{margin:.7rem 0 .2rem;font-size:.9rem}.ir-sz-btns{margin-top:.7rem}.ir-sz-btns button{min-width:0!important;white-space:normal;line-height:1.25}</style>
<p class="ir-sz-h">VPN concentrator sizing calculator</p>
<p class="ir-sz-p">Enter your own numbers to see how many simultaneous sessions and how much throughput a VPN gateway has to handle. It only does arithmetic: nothing is measured, sent or stored. To test a product, type its figures from the vendor's datasheet into the last two fields.</p>
<div class="ir-sz-grid">
<div><label for="ir-sz-users">Remote users who can connect</label><input id="ir-sz-users" type="number" inputmode="decimal" min="0" step="any" placeholder="for example 500"></div>
<div><label for="ir-sz-conc">Share connected at the same time (%)</label><input id="ir-sz-conc" type="number" inputmode="decimal" min="0" max="100" step="any" placeholder="for example 40"></div>
<div><label for="ir-sz-bwu">Average bandwidth per connected user (Mbps)</label><input id="ir-sz-bwu" type="number" inputmode="decimal" min="0" step="any" placeholder="for example 2"></div>
<div><label for="ir-sz-tun">Site-to-site tunnels</label><input id="ir-sz-tun" type="number" inputmode="decimal" min="0" step="1" placeholder="for example 4"></div>
<div><label for="ir-sz-bwt">Average bandwidth per tunnel (Mbps)</label><input id="ir-sz-bwt" type="number" inputmode="decimal" min="0" step="any" placeholder="for example 50"></div>
<div><label for="ir-sz-head">Headroom for growth and spikes (%)</label><input id="ir-sz-head" type="number" inputmode="decimal" min="0" step="any" placeholder="your choice"></div>
</div>
<p class="ir-sz-sub">Datasheet limits to compare against (optional)</p>
<div class="ir-sz-grid">
<div><label for="ir-sz-maxs">Maximum sessions or VPN peers</label><input id="ir-sz-maxs" type="number" inputmode="decimal" min="0" step="any" placeholder="from the datasheet"></div>
<div><label for="ir-sz-maxt">Maximum VPN throughput (Mbps)</label><input id="ir-sz-maxt" type="number" inputmode="decimal" min="0" step="any" placeholder="from the datasheet"></div>
</div>
<div class="ir-sz-out" id="ir-sz-out" aria-live="polite"></div>
<p class="ir-sz-msg" id="ir-sz-msg" aria-live="polite">Fill in the fields above to see the result.</p>
<div class="ir-sz-btns"><button type="button" class="ir-btn-secondary" id="ir-sz-clr">Clear all fields</button></div>
<p class="ir-tool-note">Each site-to-site tunnel counts as one session here, and vendors may count sessions differently, so check how yours does. Datasheet throughput is measured under the vendor's own conditions and real traffic can differ.</p></div>'''
tool_js=r'''<script>(function(){var ids=['users','conc','bwu','tun','bwt','head','maxs','maxt'],el={};for(var i=0;i<ids.length;i++){el[ids[i]]=document.getElementById('ir-sz-'+ids[i]);if(!el[ids[i]])return}
var out=document.getElementById('ir-sz-out'),msg=document.getElementById('ir-sz-msg'),clr=document.getElementById('ir-sz-clr');if(!out||!msg||!clr)return;
function num(id){var v=el[id].value.trim();if(v==='')return{v:0,empty:true};var n=Number(v);return{v:n,empty:false,bad:!isFinite(n)||n<0}}
function r1(x){return Math.round(x*10)/10}
function card(k,v){var d=document.createElement('div'),b=document.createElement('b'),s=document.createElement('span');b.textContent=v;s.textContent=k;d.appendChild(b);d.appendChild(s);out.appendChild(d)}
function fit(label,demand,cap,unit){if(!(cap>0))return null;var pct=r1(demand/cap*100);return label+': demand is '+pct+'% of the stated limit'+(demand>cap?', which is over it by '+r1(demand-cap)+' '+unit+'.':', leaving '+r1(cap-demand)+' '+unit+' spare.')}
function calc(){out.textContent='';var f={},any=false,bad=false;for(var i=0;i<ids.length;i++){f[ids[i]]=num(ids[i]);if(!f[ids[i]].empty)any=true;if(f[ids[i]].bad)bad=true}
if(bad){msg.textContent='Use zero or positive numbers only.';return}
if(f.conc.v>100){msg.textContent='The share connected at the same time cannot be above 100%.';return}
var demandFields=f.users.v>0||f.tun.v>0;if(!any||!demandFields){msg.textContent='Fill in the fields above to see the result.';return}
var users=Math.ceil(f.users.v*f.conc.v/100),tun=Math.ceil(f.tun.v),sessions=users+tun,mbpsU=users*f.bwu.v,mbpsT=tun*f.bwt.v,base=mbpsU+mbpsT,total=base*(1+f.head.v/100);
card('Peak simultaneous sessions',String(sessions));card('Throughput from users (Mbps)',String(r1(mbpsU)));card('Throughput from tunnels (Mbps)',String(r1(mbpsT)));card('Required throughput with headroom (Mbps)',String(r1(total)));
var lines=[],a=fit('Sessions',sessions,f.maxs.v,'sessions'),b=fit('Throughput',total,f.maxt.v,'Mbps');if(a)lines.push(a);if(b)lines.push(b);
msg.textContent=lines.length?lines.join(' '):'Peak sessions are users times the share connected, plus tunnels. Required throughput adds user and tunnel bandwidth, then your headroom. Enter datasheet limits to compare.'}
for(var j=0;j<ids.length;j++)el[ids[j]].addEventListener('input',calc);
clr.addEventListener('click',function(){for(var k=0;k<ids.length;k++)el[ids[k]].value='';calc()})})();</script>'''
