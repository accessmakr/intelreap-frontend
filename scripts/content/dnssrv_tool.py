"""Resolver test plus per-device steps. The test runs only on tap."""
import json
DEVICES=[
('windows','Windows',['Open the Start menu, type <code>cmd</code> and open Command Prompt.','Type <code>ipconfig /all</code> and press Enter.','Find the adapter you are using (Wi-Fi or Ethernet) and read <strong>DNS Servers</strong>.','In PowerShell, <code>Get-DnsClientServerAddress</code> lists the same addresses per adapter.']),
('mac','Mac',['Choose the Apple menu, then System Settings.','Click Network, then the connection you are using.','Click Details, then DNS.']),
('ios','iPhone or iPad',['Open Settings, then Wi-Fi.','Tap the &#9432; icon next to your network.','Find the DNS section and tap Configure DNS. Manual lists servers someone typed in; Automatic means the network supplies them.','To see the automatic servers, check your router. This setting does not cover mobile data.']),
('android','Android',['On a Pixel phone, open Settings, tap Network &amp; internet, then Private DNS. Other phones may word it differently, so search Settings for Private DNS.','A provider hostname there means that provider answers your lookups.','On Automatic or Off, the network supplies the server. Check your router or run the test above.']),
('linux','Linux',['Open a terminal.','On systems that use systemd-resolved, run <code>resolvectl status</code> and read <strong>DNS Servers</strong> under your connection.','Otherwise run <code>cat /etc/resolv.conf</code> and read the <code>nameserver</code> lines.','An address of 127.0.0.53 is a local helper, not the server it forwards to.']),
('chromeos','Chromebook',['Open Settings and go to the Network section.','Select the connection you are using.','Expand Network and read Name servers.']),
('router','Router',['Type your router&#8217;s address, often <code>192.168.1.1</code> or <code>192.168.0.1</code>, into a browser.','Sign in and find the Internet, WAN or DHCP settings.','Read the primary and secondary DNS fields. Automatic means your internet provider supplies them.'])]
tool_html=('''<div class="ir-tool" id="ir-tool"><style>.ir-dn-btn{font:inherit;min-height:44px;padding:.55rem .9rem;border-radius:8px;border:1px solid color-mix(in srgb,currentColor 30%,transparent);background:transparent;color:inherit;cursor:pointer}.ir-dn-btn[aria-pressed="true"]{border-color:var(--color-accent-primary,#0ea5e9);background:color-mix(in srgb,var(--color-accent-primary,#0ea5e9) 18%,transparent);font-weight:700}.ir-dn-chips{display:flex;flex-wrap:wrap;gap:.45rem;margin:.6rem 0 0}.ir-dn-go{width:100%;margin-top:.9rem;font-weight:700;border-color:var(--color-accent-primary,#0ea5e9)}.ir-dn-go:disabled{opacity:.6;cursor:wait}.ir-dn-card{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:8px;padding:.8rem 1rem;margin-top:.9rem}.ir-dn-k{display:block;font-size:.72rem;opacity:.65;margin-top:.55rem}.ir-dn-v{display:block;font-weight:700;overflow-wrap:anywhere}</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">DNS resolver test</span></div>
<p class="ir-tool-note" id="ir-dn-consent">Tapping the button contacts an outside test service, which sees your IP address and your DNS resolver. The resolver&#8217;s address is then looked up in a public network database through a public DNS service. Nothing runs until you tap.</p>
<button type="button" class="ir-dn-btn ir-dn-go" id="ir-dn-go" aria-describedby="ir-dn-consent">Test my DNS</button>
<div id="ir-dn-out" role="status" aria-live="polite"></div>
<p class="ir-tool-note"><strong>Check it on your device.</strong> Your device is picked automatically; tap to change it.</p>
<div class="ir-dn-chips" role="group" aria-label="Device">'''+''.join(f'<button type="button" class="ir-dn-btn" data-d="{k}" aria-pressed="false">{l}</button>' for k,l,_ in DEVICES)+'''</div><ol class="ir-steps" id="ir-dn-steps"></ol></div>''')
tool_js='<script>(function(){var D='+json.dumps({k:s for k,_,s in DEVICES})+r''';
var go=document.getElementById('ir-dn-go'),o=document.getElementById('ir-dn-out'),st=document.getElementById('ir-dn-steps');if(!go||!o||!st)return;
var chips=[].slice.call(document.querySelectorAll('.ir-dn-chips [data-d]'));
function pick(k){chips.forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-d')===k))});st.innerHTML=D[k].map(function(x){return'<li>'+x+'</li>'}).join('')}
chips.forEach(function(b){b.addEventListener('click',function(){pick(b.getAttribute('data-d'))})});
var u=navigator.userAgent||'';
pick(/iPhone|iPad|iPod/.test(u)||(/Macintosh/.test(u)&&navigator.maxTouchPoints>1)?'ios':/Android/.test(u)?'android':/CrOS/.test(u)?'chromeos':/Windows/.test(u)?'windows':/Macintosh/.test(u)?'mac':/Linux/.test(u)?'linux':'router');
function get(url,hd){var c=new AbortController(),t=setTimeout(function(){c.abort()},8000);return fetch(url,{headers:hd||{},cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',signal:c.signal}).then(function(r){if(!r.ok)throw 0;return r.json()}).finally(function(){clearTimeout(t)})}
var P=[['https://cloudflare-dns.com/dns-query',{accept:'application/dns-json'}],['https://dns.google/resolve',{}]];
function txt(name){var i=0;function next(){if(i>=P.length)return Promise.reject(0);var p=P[i++];return get(p[0]+'?name='+encodeURIComponent(name)+'&type=TXT',p[1]).then(function(j){var a=(j.Answer||[]).filter(function(r){return r.type===16});if(!a.length)throw 0;return String(a[0].data).replace(/"/g,'')}).catch(next)}return next()}
function rev(ip){var m=/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/.exec(ip);if(m){for(var i=1;i<5;i++)if(+m[i]>255)return null;return m[4]+'.'+m[3]+'.'+m[2]+'.'+m[1]+'.origin.asn.cymru.com'}
if(!/^[0-9a-fA-F:]+$/.test(ip)||ip.indexOf(':')<0)return null;var d=ip.split('::');if(d.length>2)return null;var h=d[0]?d[0].split(':'):[],l=d.length>1&&d[1]?d[1].split(':'):[],w=h;
if(d.length===2){var z=8-h.length-l.length;if(z<1)return null;while(z--)w.push('0');w=w.concat(l)}if(w.length!==8)return null;var s='';for(var k=0;k<8;k++){if(!/^[0-9a-fA-F]{1,4}$/.test(w[k]))return null;s+=('0000'+w[k]).slice(-4).toLowerCase()}return s.split('').reverse().join('.')+'.origin6.asn.cymru.com'}
function owner(ip){var n=rev(ip);if(!n)return Promise.resolve(null);return txt(n).then(function(t){var asn=(t.split('|')[0]||'').trim().split(' ')[0];if(!/^\d+$/.test(asn))return null;return txt('AS'+asn+'.asn.cymru.com').then(function(x){var p=x.split('|');return{asn:asn,name:(p[4]||'').trim()}}).catch(function(){return{asn:asn,name:''}})}).catch(function(){return null})}
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e}
function row(c,k,v){c.appendChild(el('span','ir-dn-k',k));c.appendChild(el('span','ir-dn-v',v))}
function fail(m){o.textContent='';o.appendChild(el('p','ir-tool-note',m+' Use the steps for your device below.'))}
go.addEventListener('click',function(){go.disabled=true;go.textContent='Testing\u2026';o.textContent='';
get('https://edns.upset.dev/').then(function(j){var ip=j&&j.dns&&typeof j.dns.ip==='string'?j.dns.ip:'';if(!ip||!rev(ip)){fail('The test did not record a resolver. A proxy or blocker can cause this.');return}
return owner(ip).then(function(w){var c=el('div','ir-dn-card');row(c,'Resolver that answered for this browser',ip);row(c,'Network it belongs to',w?(w.name||'Name not available')+' (AS'+w.asn+')':'Could not be looked up');
var e=j.edns&&typeof j.edns.ip==='string'&&rev(j.edns.ip)?j.edns.ip:'';row(c,'Part of your network address passed on',e?'Yes: '+e:'None seen');o.textContent='';o.appendChild(c);
o.appendChild(el('p','ir-tool-note','The address is the one the resolver uses to ask other servers, so it often differs from the address in your settings. If your browser uses secure DNS or a VPN is on, this shows that service.'))})}).catch(function(){fail('The test service could not be reached.')}).finally(function(){go.disabled=false;go.textContent='Test again'})});
})();</script>'''
