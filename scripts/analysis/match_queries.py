#!/usr/bin/env python3
"""Match Search Console queries to existing pages and planned new articles (docs/QUALITY-QUEUE.md section 5).
Input : docs/data/gsc-queries-2026-11-06_to_2026-12-03.txt (tab rows: query, clicks, impressions, ctr, position)
Output: docs/data/query-page-match-2026-12-18.tsv and a summary on stdout.
Rules are keyword regexes, first match wins, so buckets are approximate (for example 'N P2/P3/P4 my-ip' also catches
some reverse-lookup phrasing). Use the TSV to re-cut. 'E ...' = topic of an existing rebuilt page, 'N ...' = a planned new article."""
import re,collections,os
D=os.path.join(os.path.dirname(__file__),'..','..','docs','data')
rows={}
for l in open(os.path.join(D,'gsc-queries-2026-11-06_to_2026-12-03.txt'),encoding='utf-8',errors='replace'):
    p=l.rstrip('\n').replace('\ufffc','').split('\t')
    if len(p)==5 and re.match(r'^[\d,]+$',p[1]) and re.match(r'^[\d,]+$',p[2]):
        rows[p[0].strip().lower()]=(int(p[1].replace(',','')),int(p[2].replace(',','')),float(p[4]))
R=[('E webgl',r'webgl|webgpu|graphics adapter|chrome://gpu|gpu process|hardware acceleration|blocklist'),
('E two-isps',r'(two|2|dual|multiple|more than one|second|secondary|different|several|extra|another|both|1 house).{0,30}(isp|internet provider|providers|wifi provider|broadband|internet service|internet connection|wan|internet)|dual wan|load balanc|failover|isps? in one|isp.*one house|one house.*(isp|provider)|two isp|2 isp'),
('E concentrator',r'concentrator'),
('E passthrough',r'pass.?through|pptp|l2tp|ipsec'),
('E fingerprint',r'fingerprint'),
('E webrtc',r'webrtc|web rtc|rtc leak'),
('E vpn-mac',r'\bmac\b|mac address'),
('E reverse-ip',r'reverse ip|ip reverse|reverse lookup ip|domain name by ip|domains? (on|hosted|by) ip|websites? (on|hosted) ip|find domain'),
('E slow-dns',r'slow dns|dns (lookup )?slow|fix slow dns|dns.*(slow|speed|faster)'),
('E speed-fluct',r'fluctuat|speed (drop|vary|varies|inconsistent)|inconsistent (internet|speed)|internet (keeps|drops)'),
('E printer',r'printer'),
('E router-ip',r'router|192\.168|gateway|10\.0\.0'),
('E gpu',r'\bgpu\b|graphics card|video card'),
('E privacy',r'privacy|private browsing|incognito|protect your|secure personal|personal (data|information)|identity'),
('N D6 reverse-dns',r'reverse dns|ptr\b|rdns'),
('N D3-D5 dns/records',r'dns lookup|nslookup|\bdig\b|dns record|a record|mx record|mx lookup|txt record|cname|dns check|dns propag'),
('N D2 my-dns-server',r'my dns|dns server|name server|nameserver|8\.8\.8\.8|1\.1\.1\.1|dns settings'),
('N S3 latency',r'latency|\bping\b|jitter|packet loss|lag\b'),
('N S6 vpn-slow',r'vpn.{0,20}(slow|speed)|slow.{0,20}vpn'),
('N S1-S2 speed/mbps',r'mbps|\bgig\b|gigabit|good internet speed|fast (is|enough)|internet speed (is|for)|how much speed|what speed|download speed|upload speed|bandwidth|internet speed'),
('N P9 hide-ip',r'hide.{0,12}ip|mask.{0,12}ip|ip.{0,12}(hide|mask|anonym)|change.*location'),
('N P6/P7 change-ip',r'change.{0,15}ip|new ip|ip.{0,10}change|release|renew|static ip|dynamic ip|dhcp'),
('N P10 ip-hacked',r'ip.{0,12}hack|hack.{0,12}ip|ddos|can someone.*ip'),
('N P12 email-header',r'email header|trace email|email.*ip|sender|spam'),
('N P15 roku',r'roku'),
('N P16 teredo',r'teredo'),
('N P18 website-ip',r'ip of (a )?(website|domain|site|url)|(website|domain|url|site).{0,10}ip|domain to ip|ip from domain|ping.*website'),
('N P19 ip-lookup',r'ip.{0,6}(lookup|location|locat|trace|geolocat|tracker|finder|whois|info|details|owner)|where is (this |that )?ip|whois|asn|isp lookup|who owns'),
('N P2/P3/P4 my-ip',r'my ip|what is (an )?ip|ip address (on|of)|find.{0,20}ip|ip address'),
('N W1 webrtc-what',r'webrtc')]
def cls(q):
    for n,p in R:
        if re.search(p,q): return n
    return 'UNMATCHED'
out=[(q,)+v+(cls(q),) for q,v in rows.items()]
out.sort(key=lambda x:-x[2])
with open(os.path.join(D,'query-page-match-2026-12-18.tsv'),'w',encoding='utf-8') as f:
    f.write('# Output of scripts/analysis/match_queries.py. First-match keyword rules, approximate. Source: gsc-queries-2026-11-06_to_2026-12-03.txt (top ~1000 queries only; Search Console hides most queries).\nquery\tclicks\timpressions\tposition\tbucket\n')
    for q,c,i,p,b in out: f.write(f'{q}\t{c}\t{i}\t{p}\t{b}\n')
agg=collections.defaultdict(lambda:[0,0,0])
for q,c,i,p,b in out: a=agg[b]; a[0]+=1; a[1]+=i; a[2]+=c
tot=sum(v[1] for v in agg.values()); ex=sum(v[1] for k,v in agg.items() if k.startswith('E '))
print('queries',len(out),'impressions',tot,'| on existing-page topics',ex,f'({100*ex/tot:.0f}%)')
for k,v in sorted(agg.items(),key=lambda x:-x[1][1]): print(f'{k:26} queries {v[0]:4} impressions {v[1]:5} clicks {v[2]:3}')
