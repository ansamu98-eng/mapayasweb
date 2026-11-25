"""Baja la foto oficial de cada producto de fotos/fuentes.json y la deja en fotos/<id>.webp (800 px, fondo blanco)."""
import io, json, os, re, urllib.request, urllib.parse
from PIL import Image

UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
D = 'fotos'

def get(url, binary=False):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9', 'Accept': '*/*'})
    with urllib.request.urlopen(req, timeout=25) as r:
        data = r.read()
    return data if binary else data.decode('utf-8', 'ignore')

def candidatos(url):
    out = []
    if '/products/' in url:
        try:
            j = json.loads(get(url.split('?')[0].rstrip('/') + '.json'))
            out += [im['src'] for im in j.get('product', {}).get('images', [])[:1]]
        except Exception:
            pass
    try:
        html = get(url)
    except Exception as e:
        print('   no abre', url, e); return out
    for pat in [r'<meta[^>]+property=["\']og:image(?::secure_url)?["\'][^>]+content=["\']([^"\']+)',
                r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image',
                r'<meta[^>]+name=["\']twitter:image["\'][^>]+content=["\']([^"\']+)']:
        out += re.findall(pat, html, re.I)
    for m in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            j = json.loads(m.strip())
            for o in (j if isinstance(j, list) else [j]):
                im = o.get('image') if isinstance(o, dict) else None
                if isinstance(im, list): im = im[0] if im else None
                if isinstance(im, dict): im = im.get('url')
                if isinstance(im, str): out.append(im)
        except Exception:
            pass
    return [urllib.parse.urljoin(url, u.replace('&amp;', '&')) for u in out if u and not u.endswith('.svg')]

def guardar(pid, img_url):
    if img_url.startswith('//'): img_url = 'https:' + img_url
    im = Image.open(io.BytesIO(get(img_url, True)))
    if im.width < 250 or im.height < 250: raise ValueError('imagen muy chica')
    im = im.convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
    s = max(im.size); sq = Image.new('RGB', (s, s), (255, 255, 255)); sq.paste(im, ((s - im.width) // 2, (s - im.height) // 2))
    sq.thumbnail((800, 800)); sq.save(os.path.join(D, pid + '.webp'), 'WEBP', quality=82)

fuentes = json.load(open(os.path.join(D, 'fuentes.json'), encoding='utf-8'))
faltan = []
for pid, urls in fuentes.items():
    if pid.startswith('_') or os.path.exists(os.path.join(D, pid + '.webp')): continue
    ok = False
    for u in urls:
        for c in candidatos(u)[:4]:
            try:
                guardar(pid, c); print('OK', pid, '<-', c); ok = True; break
            except Exception as e:
                print('   falla', c, e)
        if ok: break
    if not ok: faltan.append(pid); print('FALTA', pid)
ids = sorted(f[:-5] for f in os.listdir(D) if f.endswith('.webp'))
json.dump(ids, open(os.path.join(D, 'index.json'), 'w'))
json.dump(faltan, open(os.path.join(D, 'faltan.json'), 'w'))
print(len(ids), 'fotos;', len(faltan), 'faltan')
