#!/usr/bin/env python3
"""Every page with a research record must cite only pages listed as opened in it, and the record must map queries and leaders.
PENDING lists new articles whose record is still owed; remove each entry when its record is written."""
import glob,os,re,sys
PENDING={'find-ip-address-on-iphone-android','change-ip-address-of-device','does-ip-address-change','reverse-dns-lookup','what-is-my-dns-server'}
NEW_SINCE='2026-12-26'
def main():
    import json
    d=json.load(open('docs/data/page-dates.json'))['pages']; bad=0; n=0
    for page,e in d.items():
        if not page.startswith('learn/') or page.endswith('index.html') or e['published']<NEW_SINCE: continue
        slug=page[6:-5]
        if slug in PENDING: print('owed:',slug); continue
        f=f'docs/research/{slug}.md'; n+=1
        if not os.path.exists(f): bad+=1; print(slug,'has no research record'); continue
        r=open(f).read()
        for h in ('## Mapped queries','## Leading pages read in full','## Cited pages opened'):
            if h not in r: bad+=1; print(slug,'record lacks',h)
        html=open(page).read(); i=html.find('Sources &amp; References'); i=i if i>0 else html.find('Sources & References')
        for u in set(re.findall(r'href="(https://[^"]+)"',html[i:html.find('</ol>',i)+5 if i>0 else 0])):
            if u.replace('&amp;','&') not in r: bad+=1; print(slug,'cites a page not recorded as opened:',u)
    print(f'{n} records checked, {bad} problems, {len(PENDING)} owed')
    return 1 if bad else 0
if __name__=='__main__': sys.exit(main())
