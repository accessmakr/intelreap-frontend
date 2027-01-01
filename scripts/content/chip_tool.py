"""Before-and-after IP check. The first reading is kept in this tab only."""
tool_html='''<div class="ir-tool" id="ir-tool"><style>.ir-ch-btn{font:inherit;min-height:48px;width:100%;margin-top:.5rem;padding:.6rem .9rem;border-radius:8px;border:1px solid color-mix(in srgb,currentColor 30%,transparent);background:transparent;color:inherit;cursor:pointer;font-weight:700}.ir-ch-go{border-color:var(--color-accent-primary,#0ea5e9)}.ir-ch-btn:disabled{opacity:.45;cursor:default}.ir-ch-card{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:8px;padding:.8rem 1rem;margin-top:.8rem}.ir-ch-card span{display:block;font-size:.72rem;opacity:.65;margin-top:.45rem}.ir-ch-card b{display:block;overflow-wrap:anywhere}</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">Did my IP change?</span></div>
<button type="button" class="ir-ch-btn ir-ch-go" id="ir-ch-a">1. Save my address now</button>
<button type="button" class="ir-ch-btn" id="ir-ch-b" disabled>2. Make your change, then check again</button>
<div id="ir-ch-out" role="status" aria-live="polite"></div>
<p class="ir-tool-note">Each check asks IntelReap for your public IP. The first reading stays in this tab.</p></div>'''
tool_js=r'''<script src="../assets/js/config.js"></script>
<script>(function(){var A=document.getElementById('ir-ch-a'),B=document.getElementById('ir-ch-b'),o=document.getElementById('ir-ch-out');if(!A||!B||!o)return;var K='ndic_ip_before',first=null;
try{var s=JSON.parse(sessionStorage.getItem(K)||'null');if(s&&typeof s.ip==='string')first=s}catch(e){}
function el(t,x){var e=document.createElement(t);if(x!==undefined)e.textContent=x;return e}
function card(rows){var c=el('div');c.className='ir-ch-card';rows.forEach(function(r){c.appendChild(el('span',r[0]));c.appendChild(el('b',r[1]))});o.textContent='';o.appendChild(c)}
function note(t){var p=el('p',t);p.className='ir-tool-note';o.appendChild(p)}
function read(){if(typeof NDIC_CONFIG==='undefined')return Promise.reject(0);var c=new AbortController(),t=setTimeout(function(){c.abort()},10000);return fetch(NDIC_CONFIG.BACKEND_URL+NDIC_CONFIG.ENDPOINTS.ipIdentity,{cache:'no-store',signal:c.signal}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){var d=j&&j.success&&j.data;if(!d||typeof d.ip!=='string'||!/^[0-9a-fA-F.:]{3,45}$/.test(d.ip))throw 0;return{ip:d.ip,isp:String(d.isp||d.org||'Not known')}}).finally(function(){clearTimeout(t)})}
function ready(){B.disabled=!first;A.textContent=first?'Start again with a new first reading':'1. Save my address now'}
function fail(){o.textContent='';note('Your address could not be read. Check your connection and try again.')}
function busy(b,on){A.disabled=on;B.disabled=on||!first}
A.addEventListener('click',function(){busy(A,true);read().then(function(r){first=r;try{sessionStorage.setItem(K,JSON.stringify(r))}catch(e){}card([['Saved address',r.ip],['Provider',r.isp]]);note('Now make one change, such as switching network or turning on a VPN. Then press the second button.')}).catch(fail).finally(function(){busy(A,false);ready()})});
B.addEventListener('click',function(){if(!first)return;busy(B,true);read().then(function(r){var v6=r.ip.indexOf(':')>-1,was6=first.ip.indexOf(':')>-1,res=r.ip===first.ip?'No, it is the same':v6!==was6?'The connection switched between IPv4 and IPv6, so compare again':'Yes, it changed';card([['Before',first.ip+' ('+first.isp+')'],['Now',r.ip+' ('+r.isp+')'],['Did it change?',res]]);if(r.ip===first.ip)note('Try another method: switch to a different network, leave the router off longer, or ask your provider.')}).catch(fail).finally(function(){busy(B,false)})});
ready();if(first)card([['Saved address',first.ip],['Provider',first.isp]])})();</script>'''
