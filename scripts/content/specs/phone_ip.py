import datetime
from svgkit import *
from phoneip_figs import WIDE
from phoneip_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
DESC="Find the IP address on your iPhone or Android phone: see your public IP with one tap and get the exact steps for your Wi-Fi address."
PUBLISHED='2026-12-29'  # fixed: a rebuild must never move a page date
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='find-ip-address-on-iphone-android',dir='learn',date=PUBLISHED,date_label='',plan='P3',tool_html=tool_html,tool_js=tool_js,
title="How to Find an IP Address on iPhone and Android",
headline="How to Find Your IP Address on an iPhone or Android Phone",
desc=DESC,
kw=["how to find an ip address on an iphone","how to find ip address on android","do phones have ip addresses","what is my phone ip address","iphone ip address","android ip address"],
about='Finding a phone’s IP address',section='Network Guides',crumb='IP Address on iPhone and Android',
h1='Find the IP Address<br><span class="ndic-highlight">on Your Phone</span>',
tagline='Your phone has more than one address. See which one you need and where to read it.',
kicker='Network Guides',cta='Show My IP',
qa_title='Two quick places, depending on which address',
qa_body="For your Wi-Fi address on an iPhone, open Settings, Wi-Fi, then tap the info button by your network. On Android, open your Wi-Fi network’s details. For the public address that websites see, tap Show my public IP on this page. On mobile data, settings often show no address.",
og_title='Find Your Phone’s <span style="color:#38bdf8">IP Address</span>',og_sub='iPhone and Android',og_chip='Wi-Fi <span style="color:#38bdf8">and public</span>',
card_desc=DESC,
panel=dict(eyebrow='Network Identity panel',h3='More about this connection',p='The <a href="/intelligence/network-identity">Network Identity panel</a> shows your public address, provider and connection type.',href='/intelligence/network-identity',btn='Open Network Identity'),
sections=[
('which','Which Address Do You Need?',"<p>Yes, phones have IP addresses: every device that uses the internet needs one. A phone on Wi-Fi has a local address inside your home, while websites see a different, public one.</p>"+fig(F1,'')+table('Pick by task',['You want to','Use'],[['Connect to a printer, TV or computer at home','The phone’s Wi-Fi address'],['Give a support team or an access list your address','The public address'],['Open your router’s settings','The router or gateway address']])+"<p>For what the numbers themselves mean, read "+A('what-is-an-ip-address','What Is an IP Address?')+"</p>"),
('iphone','On an iPhone or iPad',"<ol><li>Open Settings and tap Wi-Fi.</li><li>Tap the info button beside the connected network.</li><li>Read IP Address under IPv4 Address. IPv6 addresses are listed separately.</li></ol>"+table('What else is on that screen',['Line','What it is'],[['IP Address','Your phone’s local address'],['Subnet Mask','Which addresses count as local'],['Router','The gateway, which is your router’s address'],['Wi-Fi Address','A hardware (MAC) address, not an IP address']])+"<p>The private Wi-Fi address option on that screen concerns the hardware address. "+A('does-a-vpn-change-your-mac-address','Does a VPN Change Your MAC Address?')+" explains the difference.</p>"),
('android','On an Android Phone',table('Where to look',['Phone','Path'],[['Google Pixel','Settings, Network &amp; internet, Internet, settings icon by your network'],['Samsung Galaxy','Settings, Connections, Wi-Fi, settings icon by your network'],['Many others','Settings, About phone, Status']])+"<p>Menus differ between makers and Android versions. If you cannot find it, type IP address into the search box at the top of Settings.</p><p>The same screen often shows the gateway. To open that page and sign in, see "+A('find-router-ip-address','How to Find Your Router’s IP Address')+".</p>"),
('wifi','What a Website Sees on Wi-Fi',fig(F2,'')+"<p>Every phone and computer on the same home Wi-Fi normally shares one public address. That is why the number in your settings and the number a lookup shows are different, and both are correct.</p>"),
('mobile','On Mobile Data',fig(F3,'')+"<p>Turn Wi-Fi off, then tap Show my public IP. The result is the address your carrier presents to websites. Many carriers share one address among many customers, so it may not be unique to you.</p><p>It can change when you move or reconnect, as "+A('does-ip-address-change','Does Your IP Address Change?')+" explains.</p>"),
('odd','If the Address Looks Wrong',table('What an unusual result means',['You see','Meaning','Try'],[['An address starting 169.254','The phone gave itself an address because the network did not supply one (RFC 3927)','Turn Wi-Fi off and on, then restart the router'],['No IP address line','The phone is not fully connected, or you are on mobile data','Join the Wi-Fi network again'],['Only a long address with colons','An IPv6 address','Look for the IPv4 section, if your network provides one']])+"<p>If only this phone has the problem, forget the network in Wi-Fi settings and join it again with the password. If every device has it, the router is the likelier cause.</p>"),
('router','Find the Phone From Your Router',"<p>You can also read a phone’s local address without touching it. Sign in to the router and open its list of connected devices, then look for the phone’s name.</p><ol><li>On an iPhone, the name is under Settings, General, About.</li><li>On Android, look for Device name under About phone.</li><li>Match that name in the router’s list and read the address beside it.</li></ol><p>A phone using a private or randomised hardware address may show under a name or address you do not expect.</p>"),
('use','Using the Address',fig(F4,'')+"<p>A local address can change after a restart. If something at home needs your phone or another device to stay put, "+A('change-ip-address-of-device','How to Change the IP Address of One Device')+" covers reservations and manual settings.</p>"),
],
logic="Decide whether you need the home address or the public one, then read it from the matching place.",
method="Show my public IP asks IntelReap for the address websites see and your provider’s name. A web page cannot read your phone’s local address, so that comes from your settings. Menu names vary by version and maker.",
cites=[
('TP-Link Support: find the IP address on Android and iOS','https://www.tp-link.com/us/support/faq/2375/'),
('RFC 3927: IPv4 link-local addresses','https://www.rfc-editor.org/rfc/rfc3927'),
('Pixel Phone Help: advanced network settings','https://support.google.com/pixelphone/answer/9655181'),
],
faq_sub='Eleven questions about phone IP addresses, answered plainly.',
faq=[
("Do phones have IP addresses?","Yes. A phone gets one on Wi-Fi and one on mobile data."),
("How do I find my IP address on an iPhone?","Settings, Wi-Fi, the info button beside your network, then IP Address."),
("How do I find my IP address on Android?","Open the details of your connected Wi-Fi network, or look under About phone, Status."),
("Why does a website show a different IP from my settings?","Settings shows your local address. Websites see your router’s or carrier’s public address."),
("Where is my IP address on mobile data?","Many phones do not show it in settings. Turn Wi-Fi off and use the button on this page."),
("Is the Wi-Fi address on my iPhone the IP address?","No. That line is the hardware address. The IP address has its own line."),
("Does my phone’s IP address change?","It can, when you join another network, switch to mobile data or restart the router."),
("Do all phones on my Wi-Fi share an IP?","They usually share the public address but each has its own local one."),
("Can someone find my phone from its IP address?","A public address gives a rough area and a provider, not your exact position."),
("How do I hide my phone’s IP address from websites?","A VPN makes websites see the VPN’s address instead."),
("Which address does a printer need?","The local Wi-Fi addresses matter: both devices must be on the same network."),
],
)
