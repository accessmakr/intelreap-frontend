import datetime
from svgkit import *
from rdns_figs import WIDE
from rdns_tool import tool_html,tool_js
F1,F2,F3,F4=WIDE
DESC="Run a reverse DNS lookup on your own IP in one tap, check that the PTR name points back, and get the request to send your provider if mail checks fail."
PUBLISHED='2026-12-28'  # fixed: a rebuild must never move a page date
A=lambda u,t:'<a href="/learn/'+u+'">'+t+'</a>'
S=dict(slug='reverse-dns-lookup',dir='learn',date=PUBLISHED,date_label='',plan='D6',tool_html=tool_html,tool_js=tool_js,
title="Reverse DNS Lookup: Check and Fix PTR Records",
headline="Reverse DNS Lookup: What a PTR Record Is, How to Check It and How to Get One Set",
desc=DESC,
kw=["reverse dns lookup","ip dns reverse","what is reverse dns","what is reverse lookup in dns","what is reverse dns lookup","how to check reverse dns lookup","how to do a reverse dns lookup","how can i find hostname from ip address","ptr record"],
about='Reverse DNS',section='Network Guides',crumb='Reverse DNS Lookup',
h1='Reverse DNS<br><span class="ndic-highlight">Lookup</span>',
tagline='Check the name behind an IP address, see whether it passes the mail-server test and find out who can change it.',
kicker='Network Guides',cta='Check Reverse DNS',
qa_title='An address in, a name out',
qa_body="A reverse DNS lookup asks which hostname belongs to an IP address. The answer comes from a PTR record, set by whoever holds the address block, not by the domain owner. Tap Check my address to see yours. Mail servers expect the name to point back to the same address.",
og_title='Reverse DNS <span style="color:#38bdf8">Lookup</span>',og_sub='Check, confirm and fix PTR records',og_chip='PTR <span style="color:#38bdf8">records</span>',
card_desc=DESC,
panel=dict(eyebrow='Network Route panel',h3='Who holds your address block?',p='The network that holds an address is the one that controls its reverse record. The <a href="/intelligence/network-route">Network Route panel</a> shows which network carries your connection.',href='/intelligence/network-route',btn='Open Network Route'),
sections=[
('check','Check a Reverse DNS Record',"<p>The check above reads the PTR record for an address, then looks up the name it finds and compares the two addresses. A match is called forward-confirmed reverse DNS. A PTR record alone proves little, because whoever controls the reverse zone can write any name in it.</p>"+fig(F1,'')+"<p>The two records live in different places. The A or AAAA record sits under a domain, and the PTR record sits in a reverse zone tied to the address. That is why they can disagree. For the basics of addresses, see "+A('what-is-an-ip-address','What Is an IP Address?')+"</p>"+table('Reading your result',['Line','What it means'],[['Name in the PTR record','The name published for the address. None means no record was found.'],['Does the name point back?','Yes when the name resolves to the same address you checked.'],['Kind of name','Automatic names contain parts of the address or words such as dynamic, pool or dsl.'],['For sending mail','Whether the address meets the basic reverse DNS rule. Passing it does not guarantee delivery.']])),
('name','How the Reverse Name Is Built',"<p>DNS reads a name from the most specific part on the left to the most general on the right. An IP address runs the other way, so it is turned around before <code>in-addr.arpa</code> is added. IPv6 addresses are written out in full, reversed one hex digit at a time and placed under <code>ip6.arpa</code>.</p>"+fig(F2,'')+table('Reverse lookup from the command line',['System','Command'],[['Windows Command Prompt','<code>nslookup 8.8.8.8</code>'],['Windows PowerShell','<code>Resolve-DnsName 8.8.8.8 -Type PTR</code>'],['Mac and Linux','<code>dig -x 8.8.8.8 +short</code>']])+"<p>The answer comes through whichever resolver your system uses. If a result looks stale or empty, check which one that is with "+A('what-is-my-dns-server','What Is My DNS Server?')+"</p>"),
('mail','Why Mail Servers Need It',"<p>A receiving mail server sees the address a message comes from before it reads the message. Large providers expect that address to have a name, and most expect the name to point back.</p>"+fig(F3,'')+table('What large mail providers ask of sending servers',['Provider','Reverse DNS rule'],[['Gmail','A PTR record for the sending address, whose hostname resolves back to that address'],['Yahoo','Valid forward and reverse DNS; names should be meaningful, not generic'],['Outlook.com','Mail servers must have valid reverse DNS records']])+"<p>If you send through an email service or a hosted mailbox, the provider looks after this for its own servers. It becomes your job when you run your own mail server or use an address reserved for you.</p>"),
('set','Who Can Set or Change It',"<p>The reverse record belongs to the holder of the address block. For a rented server that is usually a setting in the host's control panel or a support request. Business internet providers may set one on request. Home connections normally keep the provider's automatic name.</p>"+fig(F4,'')+"<ol><li>Choose the name, such as <code>mail.yourdomain.com</code>.</li><li>Point an A record, or AAAA for IPv6, from that name to your address.</li><li>Ask the provider to set the PTR record to the same name.</li><li>Wait for cached answers to expire, then check again.</li></ol><p>Blocks smaller than 256 IPv4 addresses do not divide neatly into reverse zones. RFC 2317 describes a method that uses CNAME records to hand control of such a range to the customer, but the provider has to set it up.</p>"),
('fix','Fix a Failing Reverse DNS Check',table('Common results and what to do',['Result','What to do'],[['No PTR record','Ask whoever holds the address to add one'],['Name does not point back','Add or correct the A or AAAA record for that name'],['Automatic provider name','Ask for your mail hostname instead'],['IPv4 passes, IPv6 fails','Set a PTR for the IPv6 address too, or send over IPv4'],['Old name still showing','Wait for the cache time to pass, then check again']])+"<p>Make the name your mail server announces in its greeting the same as the PTR name. A server that introduces itself as one host and resolves as another looks careless to filters.</p><p>A slow or failing reverse lookup can also be the resolver's fault, not the record's. "+A('how-to-fix-slow-dns-lookup','How to Fix Slow DNS Lookup')+" shows how to time it.</p>"),
('uses','Other Places Reverse DNS Appears',"<p>Server logs and traceroute output use PTR names to make rows of numbers readable. Google tells site owners to confirm a visitor claiming to be Googlebot with a reverse lookup, a check of the domain and a forward lookup on the name.</p><p>Reverse DNS is not a list of the websites on a server. That is a different job, explained in "+A('what-is-reverse-ip-lookup','What Is Reverse IP Lookup?')+"</p><p>To find the addresses on your own network first, start with "+'<a href="/guides/how-to-find-ip-address-of-any-device">How to Find an IP Address on Any Device</a>'+".</p>"),
],
logic="Start with the name behind the address, confirm it points back, then work out who can change it.",
method="The check asks public DNS resolvers for the record. Check my address also reads your public IP from IntelReap. Whether a name looks automatic is an estimate from its wording, and each mail provider applies its own filters on top of these rules.",
cites=[
('Google: email sender guidelines','https://support.google.com/mail/answer/81126?hl=en'),
('Yahoo Sender Hub: sender best practices','https://senders.yahooinc.com/best-practices'),
('Outlook.com Postmaster: policies','https://substrate.office.com/ip-domain-management-snds/Postmaster/Policies'),
('RFC 2317: Classless IN-ADDR.ARPA delegation','https://rfc-editor.org/rfc/rfc2317'),
('RFC 3596: DNS Extensions to Support IPv6','https://rfc-editor.org/rfc/rfc3596'),
('Google: verify requests from Google crawlers','https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests?hl=en'),
],
faq_sub='Thirteen questions about reverse DNS, answered plainly.',
faq=[
("What is a reverse DNS lookup?","It is a DNS query that asks which hostname belongs to an IP address. The answer is stored in a PTR record."),
("How do I do a reverse DNS lookup?","Use the check on this page, or run <code>nslookup</code> with the address on Windows, or <code>dig -x</code> with the address on Mac and Linux."),
("How can I find a hostname from an IP address?","Run a reverse lookup. You will get a name only if the holder of the address has published one."),
("What is a PTR record?","It is the DNS record that maps an address back to a name. It sits under in-addr.arpa for IPv4 and ip6.arpa for IPv6."),
("What is the difference between a PTR record and an A record?","An A record turns a name into an IPv4 address. A PTR record turns an address into a name. Different people can control each one."),
("Why does my IP address have no reverse DNS?","The holder of the address block has not published a name for it. Private addresses have no public record at all."),
("Can I add a PTR record in my domain's DNS?","Usually not. The record belongs to the reverse zone of the address, so ask your host or internet provider."),
("What is forward-confirmed reverse DNS?","The address resolves to a name, and that name resolves back to the same address."),
("Can one IP address have more than one PTR record?","DNS allows it, but one clear name is easier for mail filters and people to read."),
("Do I need reverse DNS for email?","Yes if you run the server that sends the mail. Hosted mail services handle it for their own servers."),
("Does IPv6 need its own PTR record?","Yes. An IPv4 record does not cover an IPv6 address."),
("How long does a PTR change take?","It depends on how long resolvers were told to cache the old answer. Check again after that time."),
("Is reverse DNS the same as reverse IP lookup?","Not always. Reverse DNS returns the published hostname. Some reverse IP tools instead list websites that point to an address."),
],
)
