"""One-tap exposure check: server-seen address and flags, compared with WebRTC public candidates."""
tool_html='''<div class="ir-tool" id="ir-tool"><style>.ir-hd-go{font:inherit;font-weight:700;width:100%;min-height:52px;border-radius:8px;border:1px solid var(--color-accent-primary,#0ea5e9);background:transparent;color:inherit;cursor:pointer}.ir-hd-go:disabled{opacity:.6;cursor:wait}.ir-hd-card{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:8px;padding:.8rem 1rem;margin-top:.8rem}.ir-hd-card span{display:block;font-size:.72rem;opacity:.65;margin-top:.5rem}.ir-hd-card b{display:block;overflow-wrap:anywhere}</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">Is my IP hidden?</span></div>
<button type="button" class="ir-hd-go" id="ir-hd-go">Check what websites see</button>
<div id="ir-hd-out" role="status" aria-live="polite"></div>
<p class="ir-tool-note">The check asks IntelReap and a public WebRTC server for your address.</p></div>'''
tool_js=r'''<script src="../assets/js/config.js"></script>
<script>(function(){var go=document.getElementById('ir-hd-go'),o=document.getElementById('ir-hd-out');if(!go||!o)return;
function el(t,x){var e=document.createElement(t);if(x!==undefined)e.textContent=x;return e}
function priv(ip){if(ip.indexOf(':')>-1)return/^(fe80|fc|fd|::1)/i.test(ip);var a=ip.split('.').map(Number);return a[0]===10||a[0]===127||(a[0]===192&&a[1]===168)||(a[0]===172&&a[1]>15&&a[1]<32)||(a[0]===169&&a[1]===254)||(a[0]===100&&a[1]>63&&a[1]<128)}
function rtc(){return new Promise(function(done){var P=window.RTCPeerConnection||window.webkitRTCPeerConnection;if(!P){done(null);return}var found=[],pc,over=false;function end(){if(over)return;over=true;try{pc.close()}catch(e){}done(found)}
try{pc=new P({iceServers:[{urls:'stun:stun.l.google.com:19302'}]});pc.createDataChannel('x');pc.onicecandidate=function(e){if(!e.candidate){end();return}var p=String(e.candidate.candidate).split(' ');if(p[7]==='srflx'&&/^[0-9a-fA-F.:]+$/.test(p[4])&&!priv(p[4])&&found.indexOf(p[4])<0)found.push(p[4])};pc.createOffer().then(function(d){return pc.setLocalDescription(d)}).catch(end);setTimeout(end,5000)}catch(e){done(null)}})}
function who(){if(typeof NDIC_CONFIG==='undefined')return Promise.reject(0);var c=new AbortController(),t=setTimeout(function(){c.abort()},10000);return fetch(NDIC_CONFIG.BACKEND_URL+NDIC_CONFIG.ENDPOINTS.ipIdentity,{cache:'no-store',signal:c.signal}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){var d=j&&j.success&&j.data;if(!d||typeof d.ip!=='string'||!/^[0-9a-fA-F.:]{3,45}$/.test(d.ip))throw 0;return d}).finally(function(){clearTimeout(t)})}
go.addEventListener('click',function(){go.disabled=true;go.textContent='Checking\u2026';o.textContent='';
Promise.all([who(),rtc()]).then(function(r){var d=r[0],w=r[1],v6=d.ip.indexOf(':')>-1,flag=d.proxy===true||d.hosting===true,other=(w||[]).filter(function(x){return(x.indexOf(':')>-1)===v6&&x!==d.ip}),alt=(w||[]).filter(function(x){return(x.indexOf(':')>-1)!==v6});
var c=el('div');c.className='ir-hd-card';function row(k,v){c.appendChild(el('span',k));c.appendChild(el('b',v))}
row('Websites see',d.ip);row('Provider',String(d.isp||d.org||'Not known'));row('Looks like a VPN, proxy or data centre',flag?'Yes':'No');
row('WebRTC in this browser',w===null?'Not available':!w.length?'Showed no public address':other.length?'Shows a DIFFERENT address: '+other.join(', '):w.indexOf(d.ip)>-1?'Shows the same address':'Shows: '+w.join(', '));
if(alt.length)row(v6?'Also seen over IPv4':'Also seen over IPv6',alt.join(', '));
row('Verdict',other.length?'Your browser may be leaking another address':flag?'Websites appear to see a VPN or server address, not a home line':'This looks like your own connection, so it is not hidden');
o.appendChild(c);if(flag&&alt.length){var n=el('p','Check that the address in the other family belongs to your VPN and not to your provider.');n.className='ir-tool-note';o.appendChild(n)}})
.catch(function(){var p=el('p','Your address could not be read. Check your connection and try again.');p.className='ir-tool-note';o.appendChild(p)}).finally(function(){go.disabled=false;go.textContent='Check again'})});})();</script>'''
