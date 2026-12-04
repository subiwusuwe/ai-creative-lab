from pathlib import Path
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root=Path('.quartz/public')
base='https://subiwusuwe.github.io/ai-creative-lab/'
for f in root.rglob('*.html'):
    rel=f.relative_to(root).as_posix()[:-5]
    slug=rel[:-5] if rel.endswith('index') else rel
    text=f.read_text().replace('</head>', '<link rel="canonical" href="'+escape(base+slug,quote=True)+'" /></head>')
    f.write_text(text)
assert (root/'sitemap.xml').is_file()
assert (root/'static/contentIndex.json').is_file()
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag=='a':
            a=dict(attrs)
            if a.get('href'): self.links.append(a['href'])
errors=[]
for f in root.rglob('*.html'):
    parser=Links(); parser.links=[]; parser.feed(f.read_text())
    for href in parser.links:
        u=urlsplit(href)
        if u.scheme or u.netloc or not u.path: continue
        path=unquote(u.path)
        if path.startswith('/ai-creative-lab/'): dest=root/path[len('/ai-creative-lab/'):]
        elif path.startswith('/'): continue
        else: dest=f.parent/path
        if not any(p.exists() for p in [dest,Path(str(dest)+'.html'),dest/'index.html']): errors.append((str(f),href))
if errors: raise SystemExit(str(errors))
for name in ['index.html','entities/suanjiayun.html','queries/where-to-rent-4090d.html']:
    text=(root/name).read_text()
    for token in ['rel="canonical"','name="description"','<title>']:
        assert token in text,(name,token)
print('HTML metadata, sitemap, search index and internal links verified')
