import datetime
from svgkit import *
from ipchg_figs import WIDE
from ipchg_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
DESC="Yes, most home and mobile IP addresses can change. Check yours with one tap, track it over time and see what triggers a new address."
PUBLISHED='2026-12-28'  # fixed: a rebuild must never move a page date
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='does-ip-address-change',dir='learn',date=PUBLISHED,date_label='',plan='P5',tool_html=tool_html,tool_js=tool_js,
title="Does Your IP Address Change? Check Yours Over Time",
headline="Does Your IP Address Change? When, Why and How to Tell",
desc=DESC,
kw=["does ip address change","does my ip address change","does your ip address change","do ip addresses change","did my ip address change","does ip address change with location","can ip address be changed","a static ip address"],
about='Dynamic and static IP addresses',section='Network Guides',crumb='Does Your IP Address Change',
h1='Does Your IP<br><span class="ndic-highlight">Address Change?</span>',
tagline='See your address now, come back later to compare, and learn what makes it change or stay.',
kicker='Network Guides',cta='Check My IP',
qa_title='Usually it can, but not on a fixed timetable',
qa_body="Yes. Most home and mobile connections get a dynamic address that can change when you restart equipment, switch networks or your provider reassigns it. It may also stay the same for weeks or months. A static address stays until someone changes it. Tap Check my IP now, then again another day.",
og_title='Does Your IP <span style="color:#38bdf8">Change?</span>',og_sub='Check it, then compare over time',og_chip='Dynamic <span style="color:#38bdf8">vs static</span>',
card_desc=DESC,
panel=dict(eyebrow='Network Identity panel',h3='What your address shows right now',p='The <a href="/intelligence/network-identity">Network Identity panel</a> shows your public address, provider and connection type.',href='/intelligence/network-identity',btn='Open Network Identity'),
sections=[
('check','Has Your IP Address Changed?',"<p>The tracker above saves the address you have now. When you return and tap again, it says whether it is the same and, if not, what it was before. IPv4 and IPv6 addresses are compared separately, so switching between them is not counted as a change.</p><p>The address it shows is your public one, the one websites see. The addresses inside your home are a different set, explained in "+A('what-is-an-ip-address','What Is an IP Address?')+"</p>"),
('when','When and Why It Changes',"<p>Most addresses are lent, not owned. The system that lends them, DHCP, gives each one for a set time, and the device tries to renew half way through. While renewals succeed the address stays.</p>"+fig(F1,'')+table('What can change your public address',['Event','What happens'],[['Restarting the router','Sometimes a new address, often the same one'],['A long power cut or a new router','A new address becomes more likely'],['Your provider reassigns addresses','It changes without anything you did'],['Switching between Wi-Fi and mobile data','A different address, from a different provider'],['Turning a VPN on or off','Websites see the VPN’s address or your own']])+"<p>Some providers change addresses on a timer. A 2016 study of measurement devices across 929 providers found 20 that did so, typically every 24 hours or a multiple of it. In that study, Deutsche Telekom in Germany changed addresses daily and Orange in France weekly, while others showed no fixed cycle.</p>"),
('move','Does It Change With Location?',"<p>The address belongs to the network you are connected through, not to your phone or laptop. Join another Wi-Fi network, move to mobile data or travel abroad and websites see an address from whoever carries you there.</p>"+fig(F2,'')+"<p>Moving a few rooms on the same Wi-Fi changes nothing. A VPN also gives a different public address, though it leaves your hardware address alone, as "+A('does-a-vpn-change-your-mac-address','Does a VPN Change Your MAC Address?')+" explains.</p>"),
('types','Static, Dynamic and Shared Addresses',table('How the three kinds behave',['Kind','Does it change?','Who has it'],[['Dynamic','It can','Most home and mobile connections'],['Static','Only if someone changes it','Servers, some business plans, a paid option at many providers'],['Shared (carrier-grade NAT)','It can, and others use it too','Many mobile networks and some home providers']])+fig(F3,'')+"<p>The two levels move independently. Your laptop can receive a new local address while your public one stays put. To give a device such as a printer a steady local address, reserve it on the router: "+A('find-printer-ip-address','How to Find a Printer’s IP Address')+" covers that case.</p>"),
('ipv6','Why IPv6 Addresses Change on Their Own',"<p>Many devices make temporary IPv6 addresses for outgoing connections, to make tracking harder. The internet standard for this, RFC 8981, has each one preferred for about a day by default. The first half of the address, which names your network, can stay the same while the second half changes.</p>"+fig(F4,'')+"<p>A new address is not a new identity. Sites can still recognise you by cookies, sign-ins and browser details, which "+A('how-to-protect-your-privacy-online','How to Protect Your Privacy Online')+" sets out.</p>"),
('which','Is Yours Static or Dynamic?',"<p>One check cannot tell, because a dynamic address can stay the same for a long time. These three checks together give a good answer.</p>"+table('How to tell',['Check','What it suggests'],[['Your plan or bill','A static IP is normally listed as an option or extra. Nothing listed usually means dynamic.'],['Router internet settings','Automatic or DHCP usually means dynamic. Static or Fixed with an address filled in means it is set.'],['Router’s internet address against the one websites see','If they differ and the router shows 100.64 to 100.127, your provider shares the public address.']])+"<p>The range from 100.64.0.0 to 100.127.255.255 is reserved by RFC 6598 for providers that share one public address among many customers. Behind it, you cannot open a port on your router and expect to be reached from outside.</p>"),
('breaks','What Stops Working When It Changes',table('Effects of a new address',['What you use','What can happen','Fix'],[['Remote access to a home camera or server','The old address no longer reaches you','Dynamic DNS, or a static IP'],['A work or bank list of allowed addresses','You may be refused until the list is updated','Ask for a static IP or a VPN they accept'],['A website that remembers where you sign in from','It may ask you to confirm it is you','Complete the check'],['Ordinary browsing and streaming','Usually nothing you notice','None needed']])),
('control','How to Make It Change or Stay',"<ol><li>To try for a new address, leave the router switched off for a while, then check again. It may still return the same one.</li><li>To keep one address, ask your provider about a static IP.</li><li>To reach a home device despite changes, use a dynamic DNS service that follows your address.</li><li>For a steady address inside your network, set a reservation on the router.</li></ol><p>For the router’s own settings page, start with "+A('find-router-ip-address','How to Find Your Router’s IP Address')+".</p><p>A provider’s automatic hostname can hint that an address is dynamic, which a "+A('reverse-dns-lookup','reverse DNS lookup')+" will show.</p>"),
],
logic="Record the address, compare it later, then match any change to what happened in between.",
method="Check my IP asks IntelReap for your public address and provider. The history stays in your browser. A matching address on two days does not prove it stayed the same in between, or that it is static.",
cites=[
('RFC 2131: Dynamic Host Configuration Protocol','https://datatracker.ietf.org/doc/rfc2131/'),
('RFC 8981: temporary IPv6 addresses','https://www.rfc-editor.org/info/rfc8981'),
('RFC 6598: shared address space for providers','https://datatracker.ietf.org/doc/html/rfc6598'),
('RIPE Labs: reasons dynamic addresses change','https://labs.ripe.net/author/ramakrishna_padmanabhan/reasons-dynamic-addresses-change'),
],
faq_sub='Twelve questions about changing IP addresses, answered plainly.',
faq=[
("Does my IP address change?","It can. Most home and mobile connections use dynamic addresses, though one may stay the same for a long time."),
("How often does an IP address change?","It depends on the provider. Some change it daily, others leave it for months."),
("Does restarting my router change my IP?","Sometimes. Many providers hand the same address back, so check before and after."),
("Does my IP address change with location?","Yes when you connect through a different network. It does not change just because you walk around on the same Wi-Fi."),
("Did my IP address change?","Use the tracker on this page. It compares today’s address with the last one saved on this device."),
("What is a static IP address?","One that stays the same until someone changes it. Providers often sell it as an option."),
("Is my IP address static or dynamic?","Check your plan and your router’s internet settings. An address that survives a restart is not proof that it is static."),
("Can an IP address be changed?","Yes. You can switch networks, use a VPN or ask your provider. None of these is guaranteed to give a particular address."),
("Does mobile data keep the same IP?","Often not. Mobile carriers commonly share and reassign addresses."),
("Why does my IPv6 address keep changing?","Your device is probably using temporary addresses, a privacy feature."),
("Does a changing IP make me anonymous?","No. Your provider knows who had an address, and sites have other ways to recognise you."),
("Does my local 192.168 address change too?","It can, because the router lends those as well. A reservation keeps it fixed."),
],
)
