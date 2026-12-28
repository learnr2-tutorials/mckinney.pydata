"""Extract the text of one chapter page of Python for Data Analysis (a Quarto
web book) to plain text, for tools/overlap.py.

Usage:
  curl -sL https://wesmckinney.com/book/<page>.html -o <dir>/<page>.html
  python3 -I tools/chapter_text.py <dir>/<page>.html <dir>/<page>.txt

Keep both files outside the package. Headings become lines starting with #,
and code blocks are kept between ``` lines.
"""
import sys, re, html
from html.parser import HTMLParser

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.out=[]; self.skip=0; self.inmain=False; self.pre=0
    def handle_starttag(self, tag, a):
        a=dict(a)
        if tag=='main': self.inmain=True
        if tag in ('script','style','nav','header','footer'): self.skip+=1
        if not self.inmain or self.skip: return
        if tag in ('h1','h2','h3','h4'): self.out.append('\n\n'+'#'*int(tag[1])+' ')
        elif tag in ('p','li','div','tr','br','blockquote','dt','dd'): self.out.append('\n')
        elif tag=='pre': self.pre+=1; self.out.append('\n```\n')
        elif tag in ('td','th'): self.out.append(' | ')
    def handle_endtag(self, tag):
        if tag in ('script','style','nav','header','footer'): self.skip=max(0,self.skip-1)
        if tag=='main': self.inmain=False
        if not self.inmain or self.skip: return
        if tag=='pre': self.pre-=1; self.out.append('\n```\n')
        elif tag in ('p','li','h1','h2','h3','h4'): self.out.append('\n')
    def handle_data(self, d):
        if self.inmain and not self.skip: self.out.append(d)

p=P(); p.feed(open(sys.argv[1],encoding='utf-8').read())
t=''.join(p.out)
t=re.sub(r'[ \t]+\n','\n',t); t=re.sub(r'\n{3,}','\n\n',t)
open(sys.argv[2],'w',encoding='utf-8').write(t)
print(sys.argv[2], len(t.split()), 'words')
