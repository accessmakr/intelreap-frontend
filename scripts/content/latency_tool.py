"""One-tap latency test: 21 small requests, first discarded. Verdict for calls uses published targets."""
tool_html='''<div class="ir-tool" id="ir-tool"><style>.ir-lt-go{font:inherit;font-weight:700;width:100%;min-height:52px;border-radius:8px;border:1px solid var(--color-accent-primary,#0ea5e9);background:transparent;color:inherit;cursor:pointer}.ir-lt-go:disabled{opacity:.6;cursor:wait}.ir-lt-big{font-size:2.6rem;font-weight:800;text-align:center;margin:.8rem 0 0}.ir-lt-sub{text-align:center;font-size:.8rem;opacity:.7}.ir-lt-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;margin-top:.8rem}.ir-lt-grid div{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:8px;padding:.6rem .8rem}.ir-lt-grid span{display:block;font-size:.72rem;opacity:.65}.ir-lt-grid b{overflow-wrap:anywhere}.ir-lt-bars{display:flex;align-items:flex-end;gap:2px;height:56px;margin-top:.8rem}.ir-lt-bars i{flex:1;background:var(--color-accent-primary,#0ea5e9);border-radius:2px 2px 0 0;min-height:2px}</style>
<div class="ir-tool-head"><span class="ir-tool-eyebrow">Latency test</span></div>
<button type="button" class="ir-lt-go" id="ir-lt-go">Start latency test</button>
<button type="button" class="ir-lt-go" id="ir-lt-mon" style="margin-top:.5rem">Monitor every 30 seconds</button>
<div class="ir-lt-big" id="ir-lt-now" aria-hidden="true">- ms</div><div class="ir-lt-sub" id="ir-lt-prog">About 10 seconds</div>
<div class="ir-lt-bars" id="ir-lt-bars" aria-hidden="true"></div>
<div id="ir-lt-out" role="status" aria-live="polite"></div>
<ol id="ir-lt-log" class="ir-steps"></ol>
<p class="ir-tool-note">The test sends small requests to public servers.</p></div>'''
tool_js=r'''<script>(function(){var go=document.getElementById('ir-lt-go'),now=document.getElementById('ir-lt-now'),prog=document.getElementById('ir-lt-prog'),bars=document.getElementById('ir-lt-bars'),out=document.getElementById('ir-lt-out');if(!go||!now||!prog||!bars||!out)return;
var ENDS=['https://www.cloudflare.com/cdn-cgi/trace','https://api.ipify.org?format=json'],TOTAL=21,GAP=400,end=null,prev=null;
function time(u){var c=new AbortController(),t0=performance.now(),to=setTimeout(function(){c.abort()},3000);return fetch(u,{method:'HEAD',mode:'no-cors',cache:'no-store',signal:c.signal}).then(function(){clearTimeout(to);return Math.max(1,Math.round(performance.now()-t0))},function(){clearTimeout(to);return null})}
function pick(){return time(ENDS[0]).then(function(a){if(a!=null){end=ENDS[0];return}return time(ENDS[1]).then(function(b){end=b!=null?ENDS[1]:null})})}
function el(t,x){var e=document.createElement(t);if(x!==undefined)e.textContent=x;return e}
function card(g,k,v){var d=el('div');d.appendChild(el('span',k));d.appendChild(el('b',v));g.appendChild(d)}
var mon=document.getElementById('ir-lt-mon'),log=document.getElementById('ir-lt-log'),on=false,runs=0,wait=null;
function stop(){on=false;clearTimeout(wait);mon.textContent='Monitor every 30 seconds'}
function after(line){if(!on)return;runs++;var li=el('li',new Date().toLocaleTimeString()+': '+line);log.appendChild(li);if(runs>=10){stop();return}wait=setTimeout(function(){if(on)go.click()},30000)}
mon.addEventListener('click',function(){if(on){stop();return}on=true;runs=0;log.textContent='';mon.textContent='Stop monitoring';if(!go.disabled)go.click()});
function done(a,failed,hidden){go.disabled=false;go.textContent='Test again';prog.textContent='Finished';out.textContent='';
if(a.length<5){now.textContent='- ms';out.appendChild(el('p',navigator.onLine===false?'Your device reports that it is offline. Turn on Wi-Fi or mobile data, then try again.':'Too few replies to judge. Check that you are online and that nothing is blocking the test, then try again.'));after('no result');return}
var s=a.slice().sort(function(x,y){return x-y}),n=s.length,med=n%2?s[(n-1)/2]:Math.round((s[n/2-1]+s[n/2])/2),j=0;for(var i=1;i<n;i++)j+=Math.abs(a[i]-a[i-1]);j=Math.round(j/(n-1));
now.textContent=med+' ms';var g=el('div');g.className='ir-lt-grid';
card(g,'Typical latency',med+' ms');card(g,'Jitter',j+' ms');card(g,'Lowest and highest',s[0]+' to '+s[n-1]+' ms');card(g,'Requests with no reply',failed+' of '+(TOTAL-1));
card(g,'Video calls',med<100&&j<30?'Within Microsoft Teams targets for delay and jitter':med>=100&&j>=30?'Delay and jitter are both above Teams targets':med>=100?'Delay is above the Teams target of 100 ms':'Jitter is above the Teams target of 30 ms');
card(g,'Voice delay',med/2<=150?'Estimated one-way delay is inside 150 ms':'Estimated one-way delay is above 150 ms');
var up=el('p','You are online: the test servers are answering.');out.appendChild(up);out.appendChild(g);after(med+' ms latency, '+j+' ms jitter, '+failed+' with no reply');if(prev){var q=el('p','Previous run: '+prev.med+' ms latency, '+prev.j+' ms jitter.');q.className='ir-tool-note';out.appendChild(q)}prev={med:med,j:j};if(hidden){var p=el('p','The page was in the background for part of the test, which can inflate readings. Run it again with the page open.');p.className='ir-tool-note';out.appendChild(p)}}
go.addEventListener('click',function(){go.disabled=true;go.textContent='Testing\u2026';out.textContent='';bars.textContent='';now.textContent='- ms';prog.textContent='Connecting\u2026';var a=[],failed=0,count=0,hidden=document.hidden;
function vis(){if(document.hidden)hidden=true}document.addEventListener('visibilitychange',vis);
function finish(){document.removeEventListener('visibilitychange',vis);done(a,failed,hidden)}
function step(){if(count>=TOTAL-1){finish();return}time(end).then(function(ms){count++;if(ms==null)failed++;else{a.push(ms);now.textContent=ms+' ms';var b=el('i');b.style.height=Math.max(3,Math.min(100,ms/3))+'%';bars.appendChild(b)}prog.textContent='Reading '+count+' of '+(TOTAL-1);if(failed>=5&&!a.length){failed=TOTAL-1;finish();return}setTimeout(step,GAP)})}
pick().then(function(){if(!end){failed=TOTAL-1;finish();return}step()})})})();</script>'''
