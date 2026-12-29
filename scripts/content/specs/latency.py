import datetime
from svgkit import *
from latency_figs import WIDE
from latency_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
DESC="Run a latency test in about 10 seconds, see your delay and jitter, and check the result against published targets for video and voice calls."
TODAY=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='what-is-a-latency-test',dir='learn',date=TODAY,date_label='',plan='S3',tool_html=tool_html,tool_js=tool_js,
title="What Is a Latency Test? Run One and Read It",
headline="What Is a Latency Test? Latency, Ping, Jitter and Loss Explained",
desc=DESC,
kw=["what is a latency test","latency test","what is latency","ping test","jitter test","good latency for gaming"],
about='Network latency testing',section='Network Guides',crumb='What Is a Latency Test',
h1='What Is a<br><span class="ndic-highlight">Latency Test?</span>',
tagline='Measure your delay with one tap and learn what the numbers mean for calls, games and browsing.',
kicker='Network Guides',cta='Run the Test',
qa_title='A stopwatch for your connection',
qa_body="A latency test times how long a small request takes to reach a server and come back, in milliseconds. Lower is better. Running many requests also shows jitter, which is how much that time varies. It measures responsiveness, not download speed. Tap Start latency test to see yours.",
og_title='What Is a <span style="color:#38bdf8">Latency Test?</span>',og_sub='Delay and jitter in 10 seconds',og_chip='Ping <span style="color:#38bdf8">and jitter</span>',
card_desc=DESC,
panel=dict(eyebrow='Live Network panel',h3='Watch your connection live',p='The <a href="/intelligence/live-network">Live Network panel</a> keeps measuring latency, jitter and stability while you use your connection.',href='/intelligence/live-network',btn='Open Live Network'),
sections=[
('how','How a Latency Test Works',"<p>The test above asks a public server for a tiny response, times it, waits a moment and asks again, twenty times. The first request is thrown away because it includes the cost of opening the connection.</p>"+fig(F1,'')+"<p>The figure it reports is the middle value of those readings, so one slow reply does not distort it. A browser cannot send a true ping, so it times a web request, which usually reads a little higher than the ping command does.</p>"),
('terms','Latency, Ping, Jitter and Loss',table('The four terms',['Term','Meaning','You notice it as'],[['Latency','Time for data to get there and back','Pauses before something responds'],['Ping','A command that measures that time','The number games often show'],['Jitter','How much latency changes between readings','Robotic or broken audio'],['Packet loss','Data that never arrives','Freezes and missing words']])+fig(F3,'')+"<p>A fast download plan can still have poor latency. The two answer different questions, and "+A('what-is-a-good-internet-speed','What Is a Good Internet Speed?')+" covers the other one.</p>"),
('good','What Is a Good Result?',table('Published targets',['Use','Target','Published by'],[['Teams calls','Round trip under 100 ms, jitter under 30 ms, loss under 1%','Microsoft'],['Voice conversation','One-way delay up to 150 ms suits most uses; above 400 ms is too much','ITU-T G.114'],['Online games','No single standard; lower and steadier is better','Check the ping your game shows']])+fig(F2,'')+"<p>Calls suffer from jitter as much as from delay, because audio has to arrive evenly. The test can only estimate one-way delay as half the round trip, and the two directions are not always equal.</p><p>Your result is to a public web server. A game or call uses its own servers, so a distant one will show higher delay than this.</p>"),
('load','Test While the Connection Is Busy',"<p>A connection can answer quickly when idle and slowly when something is downloading, because new data waits in a queue behind it. This is often called bufferbloat.</p><ol><li>Run the test while nothing else is using the connection.</li><li>Start a large download or upload on the same network.</li><li>Run the test again and compare it with the previous run shown under the result.</li></ol>"+table('Reading the two runs',['What you see','What it suggests'],[['About the same','Queues are not the problem'],['Much higher while busy','The router or modem is holding data in a long queue'],['High both times','The delay is elsewhere: signal, route or distance']])+"<p>Some routers can manage their queues to keep delay low, for example with the FQ-CoDel method described in RFC 8290. Look for a smart queue management setting.</p>"),
('causes','Where the Delay Comes From',fig(F4,'')+"<ol><li>Move closer to the router, or use a cable, and test again.</li><li>Pause uploads, backups and streams on other devices, then compare.</li><li>Turn a VPN off and on to see what it adds.</li><li>Restart the router if the numbers are far worse than usual.</li></ol><p>If readings change a lot from one run to the next, "+A('why-does-my-internet-speed-fluctuate','Why Does My Internet Speed Fluctuate?')+" shows how to compare two situations side by side.</p><p>A page that is slow only when it first opens may be waiting on name lookups, not latency in general. "+A('how-to-fix-slow-dns-lookup','How to Fix Slow DNS Lookup')+" times that part.</p><p>A company VPN sends traffic through a gateway that may be far from you, which adds delay. "+A('what-is-a-vpn-concentrator','What Is a VPN Concentrator?')+" shows where that gateway sits.</p>"),
('ping','Run a Ping Test Yourself',table('Ping from your own device',['System','Command'],[['Windows','<code>ping -n 20 example.com</code>'],['Mac and Linux','<code>ping -c 20 example.com</code>']])+"<p>The summary shows the lowest, average and highest times and any replies that were lost. Pinging your router first separates a home Wi-Fi problem from a slow internet link. "+A('find-router-ip-address','How to Find Your Router’s IP Address')+" gives the address to use.</p><p>Some servers ignore ping, so no reply from one address does not prove your connection is down.</p>"),
],
logic="Measure delay several times, look at how much it varies, then compare it with what you want to do.",
method="The test times small web requests from your browser to a public server. It cannot send a true ping or measure packet loss directly, so it reports requests with no reply. Results depend on the server, your device and what else is using the connection.",
cites=[
('Microsoft Learn: Teams network requirements','https://learn.microsoft.com/en-us/training/modules/plan-optimize-network-performance-for-teams-phone-system/2-understand-teams-network-requirements'),
('RFC 8290: the FQ-CoDel queue management method','https://www.rfc-editor.org/rfc/rfc8290.html'),
('ITU-T G.114: one-way transmission time','https://www.itu.int/rec/T-REC-G.114/index.html'),
],
faq_sub='Eleven questions about latency tests, answered plainly.',
faq=[
("What is a latency test?","A measurement of how long data takes to reach a server and return, usually repeated several times."),
("Is latency the same as ping?","Ping is a tool that measures latency. People often use the word ping for the number itself."),
("What is a good latency?","It depends on the use. Microsoft’s target for Teams calls is a round trip under 100 ms."),
("What is jitter?","The change in latency from one reading to the next. Low jitter means the delay is steady."),
("What is packet loss?","Data that is sent but never arrives. Calls and games feel it quickly."),
("Does a faster plan lower latency?","Not necessarily. Latency depends on the path and on queues, not only on bandwidth."),
("Why is my latency high on Wi-Fi?","Weak signal, interference and other devices can add delay and variation. Compare with a cable."),
("Why does latency rise during a download?","Data waits in a queue behind the download, often in the router or modem."),
("Does a VPN add latency?","It often does, because traffic takes a longer path through the VPN server. Test with it on and off."),
("Why is my game ping different from this result?","The game measures to its own server, which may be nearer or farther than the one used here."),
("How often should I test?","When something feels slow, and once when it feels fine, so you have a normal figure to compare."),
],
)
