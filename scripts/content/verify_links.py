#!/usr/bin/env python3
"""Every article links to at least 5 different pages from its body text, one link per paragraph.
FAQ, buttons, panel blocks and related-reading cards do not count.
ALLOW lists pages where no further link fits; raise the number when a suitable page exists."""
import glob,re,sys,collections
from html.parser import HTMLParser
ALLOW={'find-printer-ip-address':3,'is-300-mbps-fast':4,'gpu-troubleshooting-guide':4,'what-is-a-gpu':4}
class P(HTMLParser):
    VOID={'br','img','input','meta','link','hr','source','area','base','col','embed','track','wbr'}
    def __init__(s): super().__init__(); s.st=[]; s.par=0; s.cur=[]; s.found=[]
    def handle_starttag(s,t,a):
        if t in s.VOID: return
        a=dict(a); s.st.append((t,(a.get('class') or '')+' '+(a.get('id') or ''),a.get('aria-labelledby') or ''))
        if t=='p': s.par+=1
        if t=='a':
            h=(a.get('href') or '').replace('https://intelreap.com','')
            if re.match(r'/(learn|guides|intelligence)/[a-z]',h):
                tags=[x[0] for x in s.st]; ctx=' '.join(x[1]+' '+x[2] for x in s.st)
                if 'p' in tags and not re.search(r'faq|cta|panel|related|tool|hero|logic|cites|source|footer|nav|breadcrumb|toc|hub-card|contact|qa',ctx,re.I) and 'footer' not in tags and 'nav' not in tags:
                    s.found.append((s.par,h.split('#')[0]))
    def handle_endtag(s,t):
        for i in range(len(s.st)-1,-1,-1):
            if s.st[i][0]==t: del s.st[i:]; break
def main():
    bad=0; n=0
    for f in sorted(glob.glob('learn/*.html')+glob.glob('guides/*.html')):
        if f.endswith('index.html'): continue
        p=P(); p.feed(open(f,encoding='utf-8').read()); n+=1
        slug=f.split('/')[-1][:-5]; u=len({h for _,h in p.found}); need=ALLOW.get(slug,5)
        if u<need: bad+=1; print(f'{f}: {u} linked pages, needs {need}')
        if any(v>1 for v in collections.Counter(a for a,_ in p.found).values()): bad+=1; print(f'{f}: two links in one paragraph')
    print(f'{n} articles checked, {bad} link problems')
    return 1 if bad else 0
if __name__=='__main__': sys.exit(main())
