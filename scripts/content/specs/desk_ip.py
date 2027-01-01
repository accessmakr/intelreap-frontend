from svgkit import *
from deskip_figs import WIDE
from deskip_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
PUBLISHED='2027-01-01'  # fixed: a rebuild must never move a page date
DESC="Find your computer’s IP address on Windows, Mac or Linux: see your public IP in one tap, copy the right command and read which line is yours."
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='find-ip-address-on-windows-mac-linux',dir='learn',date=PUBLISHED,date_label='',plan='P4',tool_html=tool_html,tool_js=tool_js,
title="Find Your IP Address on Windows, Mac or Linux",
headline="How to Find Your IP Address on a Windows, Mac or Linux Computer",
desc=DESC,
kw=["how to lookup an ip address on a computer","how to check an ip address of a computer","how do i find out my computer's ip address","how to find my ip address on pc","find ip address windows","find ip address mac","linux ip address command"],
about='Finding a computer’s IP address',section='Network Guides',crumb='IP Address on Windows, Mac and Linux',
h1='Find Your IP Address<br><span class="ndic-highlight">on a Computer</span>',
tagline='Windows, Mac and Linux: the settings path, the command, and how to tell which line is yours.',
kicker='Network Guides',cta='Find My IP',
qa_title='Settings or one command',
qa_body="On Windows, open Settings, Network & internet, your connection, and read IPv4 address, or run ipconfig. On a Mac, open System Settings, Network, your connection, Details, TCP/IP. On Linux, run hostname -I. Those show your local address. For the public one websites see, tap Show my public IP.",
og_title='Find Your Computer’s <span style="color:#38bdf8">IP Address</span>',og_sub='Windows, Mac and Linux',og_chip='Local <span style="color:#38bdf8">and public</span>',
card_desc=DESC,
panel=dict(eyebrow='Network Identity panel',h3='More about this connection',p='The <a href="/intelligence/network-identity">Network Identity panel</a> shows your public address, provider and connection type.',href='/intelligence/network-identity',btn='Open Network Identity'),
sections=[
('which','Local or Public: Which Do You Need?',"<p>A computer on a home network has a local address, and it reaches websites through the router’s public one. The two are different and both are correct.</p>"+fig(F1,'')+table('Pick by task',['Task','Address to use'],[['Connect from another computer at home','Local'],['Share a file or printer on your network','Local'],['Add yourself to an outside access list','Public'],['Tell your internet provider about a fault','Both, if asked']])+"<p>What the numbers mean is covered in "+A('what-is-an-ip-address','What Is an IP Address?')+"</p>"),
('windows','Windows 11 and 10',"<ol><li>Open Settings, then Network &amp; internet.</li><li>For Wi-Fi, choose Wi-Fi and then the network you are connected to. For a cable, choose Ethernet.</li><li>Look for IPv4 address.</li></ol><p>From Command Prompt or Terminal, <code>ipconfig</code> lists every adapter, and <code>ipconfig /all</code> adds the DNS servers and the hardware address.</p>"+fig(F3,'')+"<p>PowerShell users can run <code>Get-NetIPAddress -AddressFamily IPv4</code>. The Default Gateway line is the address of your router, and "+A('find-router-ip-address','How to Find Your Router’s IP Address')+" shows what to do with it.</p>"),
('mac','Mac',"<ol><li>Choose the Apple menu, then System Settings, then Network.</li><li>Click the connection you use, then Details.</li><li>Click TCP/IP and read IP address. Router is listed with it.</li></ol>"+table('Terminal commands on a Mac',['Command','Shows'],[['<code>ipconfig getifaddr en0</code>','The address on the first network port, usually Wi-Fi on a laptop'],['<code>ifconfig</code>','Every interface; look for lines starting inet'],['<code>netstat -nr</code>','The routes; the default line names your router']])+"<p>Port names such as en0 and en1 differ between Mac models, so try both.</p>"),
('linux','Linux',table('Commands by need',['Command','Shows'],[['<code>hostname -I</code>','All your addresses, without loopback or IPv6 link-local ones'],['<code>ip -br addr</code>','Each interface with its addresses'],['<code>ip route get 1.1.1.1</code>','The source address used to reach the internet, after src'],['<code>ip route</code>','The default line names your router']])+"<p>On a desktop, you can also open the network settings and view the details of your connection. Older guides use <code>ifconfig</code>, which many current systems no longer install.</p>"),
('many','Why You May See Several Addresses',fig(F2,'')+"<p>VPN software, virtual machines and containers add adapters of their own, and each has an address. Ignore adapters shown as disconnected. The one you want belongs to the connection in use and has a gateway beside it.</p><p>With a VPN on, websites see the VPN’s public address. Your adapter’s hardware address does not change, as "+A('does-a-vpn-change-your-mac-address','Does a VPN Change Your MAC Address?')+" explains.</p>"),
('read','What the Address Tells You',fig(F4,'')+"<p>Addresses starting 192.168, 10, or 172.16 to 172.31 are private, set aside by RFC 1918. One starting 169.254 means the computer gave itself an address because the network supplied none.</p>"+table('If the address looks wrong',['You see','Try'],[['169.254 address','Reconnect, then restart the router; on Windows run <code>ipconfig /renew</code>'],['No IPv4 address at all','Check that Wi-Fi is on or the cable is seated'],['Only 127.0.0.1','No network adapter is connected'],['Address changed since yesterday','Normal for automatic addresses']])+"<p>Why it moves is covered in "+A('does-ip-address-change','Does Your IP Address Change?')+"</p>"),
('others','Finding Another Device’s Address',"<p>The commands above show this computer only. For a device connected to it or to the same network, the router’s list of connected devices is the most complete view.</p>"+table('Other devices',['You want','Where to look'],[['A printer','Its screen, its settings sheet or the router’s list'],['A phone','The phone’s Wi-Fi details'],['Any device recently contacted','<code>arp -a</code> on this computer, which lists only those it has talked to']])+"<p>For phones, see "+A('find-ip-address-on-iphone-android','How to Find an IP Address on iPhone and Android')+".</p>"),
],
logic="Decide whether you need the local or the public address, then read it from the adapter that is in use.",
method="Show my public IP asks IntelReap for the address websites see and your provider’s name. A web page cannot read your local address, so that comes from your computer. Text you paste is read in your browser and not sent. Menu names vary by version.",
cites=[
('Microsoft Support: essential network settings in Windows','https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows'),
('Microsoft Learn: ipconfig','https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig'),
('Apple Support: use DHCP or a manual IP address on Mac','https://support.apple.com/guide/mac-help/mchlp2718/mac'),
('Debian manual: hostname','https://manpages.debian.org/unstable/hostname/hostname.1.en.html'),
('RFC 1918: address allocation for private internets','https://www.rfc-editor.org/rfc/rfc1918'),
('RFC 3927: IPv4 link-local addresses','https://www.rfc-editor.org/rfc/rfc3927'),
],
faq_sub='Fourteen questions about a computer’s IP address, answered plainly.',
faq=[
("How do I find out my computer’s IP address?","Open your network settings and view the connected network, or run ipconfig on Windows, ipconfig getifaddr en0 on a Mac, or hostname -I on Linux."),
("What command shows my IP address on Windows?","ipconfig. Add /all to see DNS servers and the hardware address."),
("How do I check the IP address on a Mac?","System Settings, Network, your connection, Details, TCP/IP."),
("What is the Linux command for the IP address?","hostname -I for a short list, or ip -br addr to see it by interface."),
("Which address in ipconfig is mine?","The IPv4 Address under the adapter you are using, normally the one with a Default Gateway."),
("What is the Default Gateway?","The address of your router, not of your computer."),
("Why do I have more than one IP address?","Each adapter has its own, including VPN and virtual ones, and IPv6 adds more."),
("Why is my IP 192.168 here but different on a website?","The first is your local address. Websites see your router’s public address."),
("What does a 169.254 address mean?","The computer did not receive an address from the network."),
("What is 127.0.0.1?","The loopback address. It always means this computer itself."),
("Does my computer’s IP address change?","It can, because addresses are usually assigned automatically."),
("How do I find my public IP from a computer?","Use the Show my public IP button on this page."),
("How do I find the address of a device connected to my computer?","Check the router’s device list. The arp -a command shows only devices this computer has recently contacted."),
("Do I need administrator rights to see my IP?","Viewing it with these commands normally does not need them."),
],
)
