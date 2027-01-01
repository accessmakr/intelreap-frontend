from svgkit import *
from chip_figs import WIDE
from chip_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
PUBLISHED='2027-01-01'  # fixed: a rebuild must never move a page date
DESC="Change your IP address on a computer or phone: see which methods work, check before and after, and learn what does not change your public address."
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='how-to-change-ip-address',dir='learn',date=PUBLISHED,date_label='',plan='P6',tool_html=tool_html,tool_js=tool_js,
title="How to Change Your IP Address (What Works)",
headline="How to Change Your IP Address on a Computer or Phone",
desc=DESC,
kw=["how to change ip address","how can i change my ip address","how can i get a new ip address","how to change ip address on my computer","how do i change my ip address on my phone","can i change my iphone ip address"],
about='Changing an IP address',section='Network Guides',crumb='How to Change Your IP Address',
h1='How to Change Your<br><span class="ndic-highlight">IP Address</span>',
tagline='Pick which address you mean, try a method and check whether it really changed.',
kicker='Network Guides',cta='Check My IP',
qa_title='It depends which address you mean',
qa_body="To change the public address websites see, switch to another network, connect through a VPN, restart the router (which may or may not work) or ask your provider. To change the local address on one device, renew it or set it by hand. Check before and after to confirm.",
og_title='Change Your <span style="color:#38bdf8">IP Address</span>',og_sub='Methods that work, and a check',og_chip='Public <span style="color:#38bdf8">and local</span>',
card_desc=DESC,
panel=dict(eyebrow='VPN and Proxy panel',h3='Is your VPN showing through?',p='The <a href="/intelligence/vpn-proxy">VPN and Proxy panel</a> shows how your connection appears to websites.',href='/intelligence/vpn-proxy',btn='Open VPN and Proxy'),
sections=[
('which','Which Address Do You Want to Change?',fig(F1,'')+table('Match the goal to the address',['Your goal','Change'],[['Websites should see a different address','Public'],['Fix a clash or a stuck connection on one device','Local'],['Keep a printer or server in one place','Local, and make it fixed'],['Get a new address from your provider','Public']])+"<p>If the difference is new to you, start with "+A('what-is-an-ip-address','What Is an IP Address?')+"</p>"),
('test','Check Before and After',fig(F2,'')+"<p>Use the two buttons above. Save the address, make a single change and check again. If you restart your router or swap networks and the page reloads, the first reading is still kept while the tab stays open.</p>"),
('public','Change Your Public IP Address',table('Methods compared',['Method','How reliable','Cost to you'],[['Switch from home Wi-Fi to mobile data, or the reverse','Certain to be a different connection','Mobile data use'],['Connect through a VPN','Sites see the VPN server’s address','Usually a subscription; speed can drop'],['Use a proxy','Only the apps set to use it','Often weaker protection'],['Use Tor Browser','Only that browser; changes by design','Slow'],['Restart the router','Sometimes','A few minutes offline'],['Ask your provider','Depends on the provider','A call; some charge']])+fig(F4,'')+"<h3>Restarting the router</h3><ol><li>Save your address with the first button.</li><li>Unplug the router, and the modem if it is separate.</li><li>Wait at least several minutes. Some providers keep the address much longer.</li><li>Plug them back in, reconnect and check again.</li></ol><p>A static address will not change this way. How providers assign addresses is covered in "+A('does-ip-address-change','Does Your IP Address Change?')+"</p>"),
('computer','Renew the Local Address on a Computer',fig(F3,'')+table('Steps by system',['System','What to do'],[['Windows','Run <code>ipconfig /release</code>, then <code>ipconfig /renew</code>'],['Mac','System Settings, Network, your connection, Details, TCP/IP, Renew DHCP Lease'],['Linux','Disconnect and reconnect the network from its settings']])+"<p>You can read the new value using the steps in "+A('find-ip-address-on-windows-mac-linux','Find Your IP Address on Windows, Mac or Linux')+".</p>"),
('phone','Change Your IP Address on a Phone',table('iPhone and Android',['Goal','iPhone','Android'],[['New public address on mobile data','Airplane mode on, wait, then off','The same'],['New public address on Wi-Fi','Join another network or use a VPN','The same'],['New local address','Settings, Wi-Fi, the info button, Renew Lease','Forget the network and join again'],['Set the local address yourself','Configure IP, Manual','Edit the network, set IP settings to Static']])+"<p>Airplane mode does not guarantee a new address, because carriers can hand the same one back. To read what your phone has now, see "+A('find-ip-address-on-iphone-android','How to Find an IP Address on iPhone and Android')+".</p><p>Safari with iCloud Private Relay turned on already shows websites a temporary relay address, so compare readings with the same setting.</p>"),
('manual','Set a Local Address by Hand',"<p>Typing an address is for a device that must stay put. It needs four matching values, and a wrong one cuts the connection. Use "+A('change-ip-address-of-device','How to Change the IP Address of One Device')+" for safe values and an undo.</p>"),
('not','What Does Not Change Your Public Address',table('Common mistakes',['Action','Why it does not work'],[['Setting a manual IP on your computer','It changes only the local address'],['Private or incognito browsing','The same connection carries it'],['Clearing cookies','Removes stored data, not your address'],['Changing the DNS server','Changes who answers name lookups'],['Changing the MAC address','Seen only on your local network, though some providers use it when assigning']])+"<p>The hardware address is a separate thing, as "+A('does-a-vpn-change-your-mac-address','Does a VPN Change Your MAC Address?')+" explains.</p><p>Even with a new IP, a browser can leak the old one: run the "+A('webrtc-leak-test-and-shield','WebRTC leak test')+" after turning on a VPN.</p>"),
],
logic="Choose the address you mean, note it, change one thing, then compare.",
method="Each check asks IntelReap for the address websites see. It cannot read your local address. A changed address does not make you anonymous, and whether a restart works depends on your provider. Menu names vary by version and maker.",
cites=[
('Microsoft Learn: ipconfig','https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig'),
('Microsoft Support: essential network settings in Windows','https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows'),
('Apple Support: use DHCP or a manual IP address on Mac','https://support.apple.com/guide/mac-help/mchlp2718/mac'),
('Apple Support: about iCloud Private Relay','https://support.apple.com/en-us/102602'),
('TP-Link Support: IP settings on Android and iOS','https://www.tp-link.com/us/support/faq/2375/'),
('RFC 1918: address allocation for private internets','https://www.rfc-editor.org/rfc/rfc1918'),
],
faq_sub='Fourteen questions about changing your IP address, answered plainly.',
faq=[
("Can I change my IP address?","Yes. How depends on whether you mean the public address or the local one on your device."),
("How can I get a new IP address?","Switch network, use a VPN, restart the router or ask your provider."),
("Does restarting my router change my IP?","Sometimes. Many providers give the same address back."),
("How do I change my IP address on my computer?","For the local address, release and renew it or set it by hand. For the public one, use another network or a VPN."),
("How do I change the IP address on my phone?","Switch between Wi-Fi and mobile data or use a VPN. For the local address, renew the lease or rejoin the network."),
("Can I change my iPhone’s IP address?","Yes. Renew Lease asks for a new local one. A different network or a VPN changes what websites see."),
("Does airplane mode change my IP?","It can on mobile data, but not always."),
("Does a VPN change my IP address?","Websites see the VPN server’s address while it is connected."),
("Can I choose my new IP address?","Not the public one. On your own network you can pick a free local address."),
("Is changing your IP address legal?","In many places it is, but using it to break a service’s rules or the law is not made acceptable by it. Check your local rules."),
("Will a new IP stop websites recognising me?","No. Sign-ins, cookies and browser details still identify you."),
("Why did my IP not change?","The provider kept the lease, or the address is static. Try another method."),
("Does changing DNS change my IP?","No. DNS only changes which server looks up names."),
("How do I change it back?","Reconnect to your usual network, turn off the VPN or set the device back to automatic."),
],
)
