"""Build the public reader from ordinary repository files. Run from the repo root."""
from pathlib import Path
from html import escape, unescape
from urllib.parse import quote, unquote, urlsplit
import os, re, subprocess, shutil

out = Path('_site')
out.mkdir(exist_ok=True)
repo = 'https://github.com/mh313-2/Hyper-Net'
files = sorted(p for p in Path('.').rglob('*') if p.is_file() and not p.is_symlink()
               and not any(s.startswith(('.', '_')) for s in p.parts[:-1])
               and not p.name.startswith('.') and p.parts[0] != 'Archive')
docs = [p for p in files if p.suffix.lower() in ('.md', '.html', '.htm')]
atlas = Path('Architecture-Atlas.html')
home = Path('README.md')
source = {p:p.read_text(encoding='utf-8') for p in docs}

def title(p):
    match = re.search(r'^#\s+(.+)$' if p.suffix.lower()=='.md' else r'<title>(.*?)</title>',
                      source[p], re.M|re.I)
    name = match[1] if match else p.stem.replace('-', ' ')
    return escape(unescape(name.replace('**','').replace(chr(96),'').split(' · Hyper-Net')[0]))

def route(p):
    if p == atlas:
        return 'atlas/index.html'
    # Keep the extension so Dashboard.md and Dashboard.html never collide.
    return 'lessons/' + quote(str(p)) + ('.html' if p.suffix.lower()=='.md' else '')

def relative(p, dest):
    path = os.path.relpath(dest, os.path.dirname(route(p)) or '.')
    if dest in ('index.html','atlas/index.html'):
        return path.removesuffix('index.html') or './'
    return path

def link(p, dest):
    u = urlsplit(unescape(dest))
    if u.scheme or u.netloc or not u.path or u.path.startswith('/'):
        return dest
    target = Path(os.path.normpath(p.parent / unquote(u.path)))
    if target / 'README.md' in source:
        target /= 'README.md'
    if target in source:
        result = relative(p,route(target))
    elif target in assets:
        result = relative(p,'lessons/'+quote(str(target)))
    else:
        result = repo + ('/tree/main/' if target.is_dir() else '/blob/main/') + quote(str(target))
    return escape(result + (('?' + u.query) if u.query else '') + (('#' + u.fragment) if u.fragment else ''))

def save(name, body):
    dest = out / unquote(name)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(body, encoding='utf-8')

assets = {p for p in files if p.suffix.lower() in ('.png','.jpg','.jpeg','.svg','.webp','.gif','.css','.js','.pdf','.avif','.woff2')}
for p in assets:
    dest = out / 'lessons' / p
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(p,dest)

def navigation(p):
    groups = {}
    for f in docs:
        if f != atlas:
            groups.setdefault(f.parent,[]).append(f)
    def item(f):
        current = ' aria-current="page"' if p==f else ''
        return '<a href="'+relative(p,route(f))+'"'+current+'>'+title(f)+'</a>'
    nav = ''
    for folder, pages in groups.items():
        overview = folder / 'README.md'
        pages.sort(key=lambda f:(f!=overview,f))
        if folder == Path('.'):
            nav = ''.join(item(f) for f in pages) + nav
            continue
        name = title(overview) if overview in pages else escape(str(folder).replace('-',' '))
        nav += '<details'+(' open' if p in pages else '')+'><summary>'+name+'</summary>'
        nav += ''.join(item(f) for f in pages)+'</details>'
    return nav

template = Path('.site/reader.html').read_text()
for p in docs:
    if p.suffix.lower() != '.md':
        save(route(p),source[p])
        continue
    body = subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none',str(p)],text=True)
    body = re.sub(r'((?:href|src)=")([^"]+)"',lambda m:m[1]+link(p,m[2])+'"',body)
    body = body.replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
    parts = dict(renderer=relative(p,'mermaid.min.js'), title=title(p), nav=navigation(p), article=body, origin=repo+'/blob/main/'+quote(str(p)),
                 home=relative(p,'index.html'), atlas=relative(p,route(atlas)), repo=repo)
    save(route(p),re.sub(r'@@(\w+)@@', lambda m:parts[m[1]],template))
# Preserve the previous reader addresses and standalone Atlas shortcut.
for name, dest in [('index.html','../'), ('Architecture-Atlas.html','../atlas/')]:
    save('lessons/'+name, f'<meta http-equiv="refresh" content="0;url={dest}"><a href="{dest}">Open Hyper-Net</a>')
print('Published', len(docs), 'documents')

# Generate real links and native disclosures so the map works without JavaScript.
groups = {}
for f in docs:
    if f != atlas:
        groups.setdefault(f.parent, []).append(f)

def node(f, label=None):
    kind = '<small>HTML</small>' if f.suffix.lower() != '.md' else ''
    return f'<a href="{route(f)}" data-file="{escape(str(f))}">{label or title(f)}{kind}</a>'

def branch(folder, pages, index):
    overview = folder / 'README.md'
    name = title(overview) if overview in pages else escape(folder.name.replace('-',' '))
    name = re.sub(r'^\d+\s*[·-]?\s*','',name).replace('⭐','').strip()
    number = re.match(r'\d+', folder.name)
    number = number[0] if number else f'{index+1:02}'
    pages.sort(key=lambda f:(f!=overview, f.stem.lower()=='checkpoint', f))
    links = ''.join(node(f,'Chapter overview' if f==overview else None) for f in pages)
    key = quote(str(folder),safe='')
    return (f'<details id="ch-{key}" class="branch tone{index%5}"><summary>'
            f'<span class="num">{number}</span><span>{name}</span>'
            f'<span class="count" aria-label="{len(pages)} page{"" if len(pages)==1 else "s"}">{len(pages)}</span>'
            f'<span class="plus" aria-hidden="true"></span></summary>'
            f'<div class="leaves">{links}</div></details>')

extra = groups.pop(Path('.'), [])
branches = [branch(folder,pages,i) for i,(folder,pages) in enumerate(groups.items())]
split = (len(branches)+1)//2
data = dict(left=''.join(branches[:split]),right=''.join(branches[split:]),
            total=str(len(branches)), pages=str(sum(map(len,groups.values()))),
            extras=''.join(node(f,'Study guide' if f==home else None) for f in sorted(extra,key=lambda f:f!=home)),
            atlas=route(atlas).removesuffix('index.html'), repo=repo)
save('index.html', re.sub(r'@@(\w+)@@',lambda m:data[m[1]],Path('.site/map.html').read_text()))
