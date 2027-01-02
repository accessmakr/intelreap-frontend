from svgkit import *
from hideip_figs import WIDE
from hideip_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
PUBLISHED='2027-01-02'  # fixed: a rebuild must never move a page date
DESC="Hide or mask your IP address with a VPN, Tor or a proxy: compare what each one hides, check what websites see now and find leaks."
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='how-to-hide-ip-address',dir='learn',date=PUBLISHED,date_label='',plan='P9',tool_html=tool_html,tool_js=tool_js,
title="How to Hide or Mask Your IP Address",
headline="How to Hide or Mask Your IP Address, and What Still Gives You Away",
desc=DESC,
kw=["how can i hide my ip address","can you mask your ip address","hide ip address","mask ip address","vpn vs proxy vs tor"],
about='Hiding an IP address',section='Privacy Guides',crumb='How to Hide Your IP Address',
h1='How to Hide or Mask<br><span class="ndic-highlight">Your IP Address</span>',
tagline='What a VPN, Tor, a proxy or another network really hides, and how to check that it worked.',
kicker='Privacy Guides',cta='Check My Address',
qa_title='Send your traffic through something else',
qa_body="Yes, you can mask your IP address. A VPN, Tor Browser or a proxy sends your traffic through another server, so websites see that server’s address. Another network, such as mobile data, only swaps one address for another. None of these makes you anonymous, so check for leaks afterwards.",
og_title='Hide Your <span style="color:#38bdf8">IP Address</span>',og_sub='Methods, limits and a leak check',og_chip='VPN, Tor <span style="color:#38bdf8">and proxy</span>',
card_desc=DESC,
panel=dict(eyebrow='VPN and Proxy panel',h3='A closer look at your connection',p='The <a href="/intelligence/vpn-proxy">VPN and Proxy panel</a> shows how your connection appears to websites.',href='/intelligence/vpn-proxy',btn='Open VPN and Proxy'),
sections=[
('methods','Methods Compared',fig(F1,'')+table('What each method hides',['Method','What it covers','Who can still see your address','Cost'],[['VPN','All or most traffic on the device','The VPN company','Usually paid'],['Tor Browser','That browser only','The first relay','Free, slower'],['Proxy','Only apps set to use it','The proxy operator','Often free'],['iCloud Private Relay','Safari browsing','The first relay and your provider','Part of iCloud+'],['Mobile data or other Wi-Fi','Swaps your home address for another','That network','Data or travel']])+"<p>Whichever you choose, the site must send its reply somewhere, so it always receives some address. The aim is that it is not yours. To get a different address without hiding anything, see "+A('how-to-change-ip-address','How to Change Your IP Address')+".</p>"),
('vpn','Use a VPN',fig(F2,'')+"<ol><li>Install the app from a provider you have reason to trust.</li><li>Connect to a server.</li><li>Check what websites see with the button above.</li><li>Turn on the app’s kill switch, if it has one, so traffic stops if the VPN drops.</li></ol><p>A VPN moves trust from your internet provider to the VPN company, which can see which sites you reach. Read what it says it records. Free services have to pay their costs somehow. The connection is encrypted up to the VPN server, and beyond it the website’s own HTTPS is what protects the content.</p>"),
('tor','Use Tor Browser',fig(F3,'')+"<p>Tor Browser sends traffic through relays run by volunteers, and the website sees the address of the last one, the exit relay. It also resists browser fingerprinting. It is slower than a normal browser and some sites block it.</p><p>Tor protects only what goes through it. Signing in to an account tells that site who you are, whatever address you use.</p>"),
('proxy','Use a Proxy',"<p>A proxy forwards requests for the one browser or app configured to use it. Many do not encrypt the link to you, and the operator can read unencrypted traffic. Treat free public proxies as untrusted, and never sign in to anything through one without HTTPS.</p>"),
('apple','iCloud Private Relay on Apple Devices',"<p>If you pay for iCloud+, Private Relay sends Safari browsing through two relays, and the website sees a temporary relay address. Turn it on in your Apple Account’s iCloud settings. It is not a VPN: other apps and browsers are not covered.</p>"),
('leaks','What Still Gives You Away',fig(F4,'')+table('Check after hiding',['Leak','What happens','What to do'],[['WebRTC','A browser call feature can reveal another address','Run a leak test with the VPN on'],['DNS','Lookups may still go to your provider','Check which resolver answers'],['IPv6','A VPN that handles only IPv4 can leave IPv6 exposed','Use a VPN that covers it, then check both'],['Accounts and cookies','The site already knows who you are','Use a separate browser profile'],['Browser fingerprint','Your setup can be recognised again','Use a browser that resists it']])+"<p>Start with the "+A('webrtc-leak-test-and-shield','WebRTC leak test')+". The standard for that feature, RFC 8828, notes that some VPN setups let it find your provider address as well as the VPN one.</p><p>For name lookups, "+A('what-is-my-dns-server','What Is My DNS Server?')+" shows which resolver answers you.</p><p>A new address does not change how your browser looks: "+A('what-is-device-fingerprinting','What Is Device Fingerprinting?')+" explains why.</p>"),
('limits','What Hiding an Address Does Not Do',"<ul><li>It does not stop malware or scam pages.</li><li>It does not hide what you type into a site.</li><li>It does not make unlawful use lawful, and some countries restrict these tools.</li><li>It does not hide your traffic from an employer that manages your device.</li></ul><p>For the wider picture, read "+A('how-to-protect-your-privacy-online','How to Protect Your Privacy Online')+".</p>"),
],
logic="Decide who you want to hide from, pick the tool that covers that traffic, then check for leaks.",
method="The check compares the address IntelReap sees with what your browser’s WebRTC reports. A flag for VPN or data centre comes from address databases and can be wrong either way. It does not test DNS leaks or browser fingerprinting, and no check can prove you are anonymous.",
cites=[
('Tor Project: about Tor Browser','https://support.torproject.org/tbb/tbb-4/'),
('Tor Browser manual: about','https://tb-manual.torproject.org/about'),
('Apple Support: about iCloud Private Relay','https://support.apple.com/en-us/102602'),
('RFC 8828: WebRTC IP address handling requirements','https://www.rfc-editor.org/info/rfc8828'),
],
faq_sub='Thirteen questions about hiding your IP address, answered plainly.',
faq=[
("How can I hide my IP address?","Send your traffic through a VPN, Tor Browser or a proxy, so websites see that server’s address instead."),
("Can you mask your IP address?","Yes. Masking means the site sees another address in place of yours."),
("What is the best way to hide my IP?","It depends on the need. A VPN covers the whole device, Tor Browser gives stronger anonymity for browsing, and a proxy covers one app."),
("Can I hide my IP for free?","Tor Browser is free. Free proxies and free VPNs need caution, because someone pays for the servers."),
("Is it legal to hide my IP address?","In many countries it is. Some restrict VPNs or Tor, so check your local rules."),
("Does incognito mode hide my IP?","No. It stops your browser keeping history. Websites see the same address."),
("Can my internet provider still see me with a VPN?","It sees that you connect to the VPN server, not the sites you visit through it."),
("Does a VPN make me anonymous?","No. The VPN company can see your address, and sites can recognise you by sign-ins and cookies."),
("Is Tor better than a VPN?","For anonymity while browsing it is stronger. For speed and covering every app, a VPN is easier."),
("Does a proxy hide my IP?","From the site, yes for the traffic that goes through it. It may not encrypt anything."),
("How do I hide my IP on my phone?","Use a VPN app or a Tor browser. Switching to mobile data only changes which address is seen."),
("How can I tell if my IP is hidden?","Use the button on this page with your tool turned on, and compare with it off."),
("Will hiding my IP make my connection faster?","Usually not. An extra hop tends to add delay."),
],
)
