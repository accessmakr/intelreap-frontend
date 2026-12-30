import datetime
from svgkit import *
from chgip_figs import WIDE
from chgip_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
DESC="Change the IP address of one computer, phone or printer: tap to get safe values, follow the steps for your system and undo it if needed."
PUBLISHED='2026-12-28'  # fixed: a rebuild must never move a page date
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='change-ip-address-of-device',dir='learn',date=PUBLISHED,date_label='',plan='P8',tool_html=tool_html,tool_js=tool_js,
title="How to Change the IP Address of One Device",
headline="How to Change the IP Address of One Device: Windows, Mac, Phone and Printer",
desc=DESC,
kw=["change ip address for one device","how to change ip address on home router","how to change the ip address of my device","set static ip windows 11","change local ip address","set static ip on iphone"],
about='Local IP address configuration',section='Network Guides',crumb='Change a Device IP Address',
h1='Change the IP Address<br><span class="ndic-highlight">of One Device</span>',
tagline='Give one computer, phone or printer a different or fixed local address without breaking its connection.',
kicker='Network Guides',cta='Plan My Settings',
qa_title='Reserve it on the router, or type it on the device',
qa_body="To change one device’s local IP address, either reserve a new address for it in your router, or set it to Manual on the device and enter an unused address, subnet mask, gateway and DNS server. This changes the address inside your home only. Your public address stays the same.",
og_title='Change One Device’s <span style="color:#38bdf8">IP Address</span>',og_sub='Safe values, steps and undo',og_chip='Manual <span style="color:#38bdf8">or reserved</span>',
card_desc=DESC,
panel=dict(eyebrow='Network Identity panel',h3='Your public address is separate',p='Changing a local address does not change what websites see. The <a href="/intelligence/network-identity">Network Identity panel</a> shows your public address.',href='/intelligence/network-identity',btn='Open Network Identity'),
sections=[
('plan','Get Your Values',"<p>Pick your router’s address, an ending for the new one and your device in the planner above. It fills in the rest. If you are not sure of the router’s address, "+A('find-router-ip-address','How to Find Your Router’s IP Address')+" shows where each system lists it.</p>"+fig(F3,'')+table('The four values',['Value','What to enter'],[['IP address','A free address that starts like your router’s'],['Subnet mask','Usually 255.255.255.0, the same as your other devices'],['Gateway or Router','Your router’s address'],['DNS server','Your router’s address, or a public resolver you choose']])+"<p>Note the current values before you change them. To see which DNS server is in use now, check "+A('what-is-my-dns-server','What Is My DNS Server?')+"</p>"),
('renew','Get a New Address Without Typing One',"<p>If any new address will do, ask the router again before setting anything by hand. It may give back the same one, because routers remember recent devices.</p>"+table('Ask for a new automatic address',['Device','What to do'],[['Windows','Run <code>ipconfig /release</code>, then <code>ipconfig /renew</code>'],['Mac','System Settings, Network, your connection, Details, TCP/IP, Renew DHCP Lease'],['iPhone and iPad','Settings, Wi-Fi, the info button, Renew Lease'],['Android','Turn Wi-Fi off and on, or forget the network and join again'],['Printer, console or camera','Restart it']])+table('Which method fits your reason',['Reason','Use'],[['Two devices are clashing','A new automatic address, or a reservation for one of them'],['A printer keeps moving','A router reservation'],['Port forwarding to one device','A reservation, so the rule keeps pointing at it'],['A router with no reservation option','A manual address outside the automatic range']])),
('free','Choose a Free Address',"<p>Two devices with one address will interrupt each other. Your router hands out addresses from a range, so a manual address should sit outside it. Open the router’s DHCP settings to see where the range starts and ends.</p>"+fig(F1,'')+"<p>A device that is switched off can still own an address, so a failed ping does not prove it is free. The router’s list of connected and reserved devices is a better guide.</p>"),
('reserve','Reservation or Manual Address?',table('Which to use',['Method','Best for','Watch out for'],[['Reservation on the router','Printers, consoles, cameras and laptops that travel','Menu names differ between routers'],['Manual on the device','Devices on one network, or a router without reservations','Wrong values cut the connection; a laptop may fail on other networks']])+fig(F2,'')+"<ol><li>Sign in to your router.</li><li>Find DHCP reservation, address reservation or static lease.</li><li>Pick the device from the list and enter the new address.</li><li>Restart the device or reconnect it.</li></ol>"),
('systems','Set It on Your Device',table('Where the setting is',['Device','Path'],[['Windows 11','Settings, Network &amp; internet, your connection, IP assignment, Edit'],['Mac','System Settings, Network, your connection, Details, TCP/IP'],['iPhone and iPad','Settings, Wi-Fi, the info button, Configure IP'],['Android','Wi-Fi network, edit, Advanced options, IP settings'],['Printer','Its own network menu or web page']])+"<p>On a phone the setting belongs to one Wi-Fi network. Mobile data is not affected, and other Wi-Fi networks stay automatic. For a printer, computers that saved the old address need updating, as "+A('find-printer-ip-address','How to Find a Printer’s IP Address')+" explains.</p>"),
('fix','If the Connection Stops Working',fig(F4,'')+table('Common problems',['Problem','Likely cause'],[['No internet, local devices work','Wrong gateway'],['Addresses work, website names do not','Wrong or missing DNS server'],['Connection comes and goes','Another device has the same address'],['Cannot save the values','The address and gateway are on different networks']])+"<p>To confirm the new address took effect, look it up again the usual way for your system: "+'<a href="/guides/how-to-find-ip-address-of-any-device">How to Find an IP Address on Any Device</a>'+" lists them.</p>"),
('public','Wanting a Different Public Address?',"<p>Nothing on this page changes the address websites see. That one comes from your provider or VPN, and "+A('does-ip-address-change','Does Your IP Address Change?')+" covers what makes it move.</p>"),
],
logic="Note what works now, choose between a reservation and a manual address, change one device, then confirm or undo.",
method="The planner runs in your browser and sends nothing. It assumes a home network with mask 255.255.255.0 and cannot see which addresses are in use. Menu names vary by version and maker.",
cites=[
('Microsoft Support: essential network settings in Windows','https://support.microsoft.com/en-us/windows/f21a9bbc-c582-55cd-35e0-73431160a1b9'),
('Apple Support: use DHCP or a manual IP address on Mac','https://support.apple.com/guide/mac-help/mchlp2718/mac'),
('TP-Link Support: set an IP address manually on wireless devices','https://www.tp-link.com/us/support/faq/287/'),
('Microsoft Learn: ipconfig','https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig'),
('Microsoft Learn: netsh interface','https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface'),
],
faq_sub='Eleven questions about changing a device’s IP address, answered plainly.',
faq=[
("How do I change the IP address for one device?","Reserve a new address for it on the router, or set the device to Manual and enter an unused address with the mask, gateway and DNS server."),
("Can I change a device’s IP address from my router?","Usually yes. Look for address reservation or static lease in the DHCP settings."),
("Does changing it affect my other devices?","No, unless you pick an address another device already uses."),
("Will this change my public IP address?","No. It changes only the address inside your home network."),
("What address should I choose?","One that starts the same as your router’s and sits outside its automatic range."),
("What subnet mask should I enter?","The same as your other devices use, often 255.255.255.0."),
("Why did my internet stop after I set a static IP?","The gateway or DNS server is probably wrong, or the address clashes. Switch back to automatic and check."),
("How do I go back to automatic?","Choose Automatic or DHCP for both the IP settings and DNS."),
("Is a static IP on my device the same as a static IP from my provider?","No. A provider’s static IP is a public address. This one is local."),
("How do I set a static IP on an iPhone?","Open Settings, Wi-Fi, the info button beside the network, then Configure IP and choose Manual."),
("Should a laptop have a manual address?","A router reservation is better for a laptop, because it stays automatic on other networks."),
],
)
