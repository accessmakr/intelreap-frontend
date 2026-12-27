#!/usr/bin/env python3
"""Fails when a public article or legal page carries notes about how it was written or researched.
Visitors get what the page and its tool do and their limits; research notes belong in docs/."""
import glob,html,re,sys
BAD=re.compile(r"(?<!do )(?<!can )\bI (read|opened|found|could not|could find|have not|did not (use|find|open|test)|cannot (confirm|say)|only|saw)\b|\b[Mm]y (own )?(judg\w+|reasoning|reading|inference|guide)\b"
 r"|\b[Ww]e (read|opened|fetched|tested|did not|have not|found no|checked|saw|could not|do not have|treat as)\b"
 r"|read in full|not (cited )?as authorit|search[- ](excerpt|text|result)s? |not fetched|blocks? (automated|fetching)|source code"
 r"|read for this page|used for this page|could source|outside this guide|says which is which|page (below )?does not (say|state|rank|treat)|does not state the default|\((secondary|third-party)\)|vendor (blog|help page)|this page's (own )?rule|[Mm]y general|as cited by|(setting|switch) (was )?found\b"
 r"|not a sourced|none could be sourced|no (primary|vendor|official) source|source (was|could be) (found|traced)|general practice|page-1|not (re)?checked at|was not (read|opened|tested|checked)")
def check(path):
    h=open(path,encoding='utf-8').read()
    x=re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->','',h,flags=re.S)
    x=' '.join(html.unescape(re.sub(r'<[^>]+>',' ',x)).split())
    return [x[max(0,m.start()-60):m.end()+60] for m in BAD.finditer(x)]
def main():
    files=sorted(glob.glob('learn/*.html')+glob.glob('guides/*.html')+['privacy-policy.html'])
    bad=0
    for f in files:
        for s in check(f): bad+=1; print(f'{f}: ...{s}...')
    print(f'{len(files)} pages checked, {bad} internal notes')
    return 1 if bad else 0
if __name__=='__main__': sys.exit(main())
