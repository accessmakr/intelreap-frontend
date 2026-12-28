"""IP change tracker: one tap records the public address on this device and compares it with earlier checks."""
tool_html='''<div class="ir-tool" id="ir-tool"><style>.ir-ic-btn{font:inherit;min-height:44px;padding:.55rem .9rem;border-radius:8px;border:1px solid color-mix(in srgb,currentColor 30%,transparent);background:transparent;color:inherit;cursor:pointer}.ir-ic-go{width:100%;font-weight:700;border-color:var(--color-accent-primary,#0ea5e9)}.ir-ic-btn:disabled{opacity:.6;cursor:wait}.ir-ic-card{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:8px;padding:.8rem 1rem;margin-top:.9rem}.ir-ic-k{display:block;font-size:.72rem;opacity:.65;margin-top:.55rem}.ir-ic-v{display:block;font-weight:700;overflow-wrap:anywhere}.ir-ic-log{list-style:none;padding:0;margin:.4rem 0 0}.ir-ic-log li{padding:.45rem 0;border-top:1px solid color-mix(in srgb,currentColor 14%,transparent);overflow-wrap:anywhere;font-size:.85rem}</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">IP change tracker</span></div>
<button type="button" class="ir-ic-btn ir-ic-go" id="ir-ic-go">Check my IP</button>
<div id="ir-ic-out" role="status" aria-live="polite"></div>
<div id="ir-ic-hist"></div>
<p class="ir-tool-note">Your history is saved only on this device.</p></div>'''
tool_js=r'''<script src="../assets/js/config.js"></script>
<script>(function(){var go=document.getElementById('ir-ic-go'),o=document.getElementById('ir-ic-out'),hb=document.getElementById('ir-ic-hist');if(!go||!o||!hb)return;var K='ndic_ip_history',mem=[];
function load(){try{var a=JSON.parse(localStorage.getItem(K)||'null');if(Array.isArray(a))return a.filter(function(e){return e&&typeof e.ip==='string'&&isFinite(e.first)&&isFinite(e.last)})}catch(e){}return mem}
function save(a){mem=a;try{localStorage.setItem(K,JSON.stringify(a));return true}catch(e){return false}}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e}
function row(c,k,v){c.appendChild(el('span','ir-ic-k',k));c.appendChild(el('span','ir-ic-v',v))}
function day(t){return new Date(t).toLocaleString(undefined,{day:'numeric',month:'short',year:'numeric',hour:'2-digit',minute:'2-digit'})}
function fam(ip){return ip.indexOf(':')>-1?6:4}
function net64(ip){var d=ip.toLowerCase().split('::'),h=d[0]?d[0].split(':'):[],l=d.length>1&&d[1]?d[1].split(':'):[];if(d.length>1){var z=8-h.length-l.length;while(z-->0)h.push('0');h=h.concat(l)}return h.slice(0,4).map(function(x){return parseInt(x,16)}).join(':')}
function hist(){var a=load();hb.textContent='';if(!a.length)return;var c=el('div','ir-ic-card');c.appendChild(el('span','ir-ic-k','Your history, newest first'));var ul=el('ul','ir-ic-log');a.slice().sort(function(x,y){return y.last-x.last}).forEach(function(e){var li=el('li');li.appendChild(el('strong','',e.ip));li.appendChild(el('div','',(e.isp||'Provider not known')+' \u00b7 '+(e.first===e.last?day(e.first):day(e.first)+' to '+day(e.last))));ul.appendChild(li)});c.appendChild(ul);var b=el('button','ir-ic-btn','Clear history');b.type='button';b.addEventListener('click',function(){mem=[];try{localStorage.removeItem(K)}catch(e){}hist();o.textContent='';o.appendChild(el('p','ir-tool-note','History cleared.'))});c.appendChild(b);hb.appendChild(c)}
function show(ip,isp){var now=Date.now(),a=load().slice(),same=a.filter(function(e){return fam(e.ip)===fam(ip)}).sort(function(x,y){return y.last-x.last}),prev=same[0],verdict,note='';
if(prev&&prev.ip===ip){verdict='No change since '+day(prev.first);prev.last=now;if(isp)prev.isp=isp}
else{if(!prev)verdict=a.length?'First check of an IPv'+fam(ip)+' address. Saved.':'First check saved. Come back later to compare.';
else{verdict='Changed since '+day(prev.last);if(prev.isp&&isp&&prev.isp!==isp)note='You are on a different provider or network than last time.';else if(fam(ip)===6&&net64(ip)===net64(prev.ip))note='Only the device part changed. The network part is the same, which is normal for IPv6.'}
a.push({ip:ip,isp:isp,first:now,last:now});if(a.length>20)a=a.slice(-20)}
var kept=save(a),c=el('div','ir-ic-card');row(c,'Your public address now',ip);row(c,'Provider',isp||'Not known');row(c,'Result',verdict);if(prev&&prev.ip!==ip)row(c,'Previous address',prev.ip);o.textContent='';o.appendChild(c);if(note)o.appendChild(el('p','ir-tool-note',note));if(!kept)o.appendChild(el('p','ir-tool-note','This browser is not saving history, so it will be lost when you close the page.'));hist()}
function fail(){o.textContent='';o.appendChild(el('p','ir-tool-note','Your address could not be read. Check your connection and try again.'))}
go.addEventListener('click',function(){if(typeof NDIC_CONFIG==='undefined'){fail();return}go.disabled=true;go.textContent='Checking\u2026';var c=new AbortController(),t=setTimeout(function(){c.abort()},10000);
fetch(NDIC_CONFIG.BACKEND_URL+NDIC_CONFIG.ENDPOINTS.ipIdentity,{cache:'no-store',signal:c.signal}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){var d=j&&j.success&&j.data;if(!d||typeof d.ip!=='string'||!/^[0-9a-fA-F.:]{3,45}$/.test(d.ip))throw 0;show(d.ip,String(d.isp||d.org||''))}).catch(fail).finally(function(){clearTimeout(t);go.disabled=false;go.textContent='Check my IP'})});
hist()})();</script>'''
