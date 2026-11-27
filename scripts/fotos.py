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
    if re.search(r'\.(png|jpe?g|webp)(\?|$)', url, re.I) or 'cloudfront.net' in url or '/dw/image/' in url:
        return [url]  # ya es la foto directa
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

TIENDAS = {  # tiendas oficiales en Shopify: se busca el producto por nombre
    'good molecules': 'www.goodmolecules.com', 'medicube': 'themedicube.com', 'truly': 'www.trulybeauty.com',
    'k18': 'www.k18hair.com', 'mixsoon': 'mixsoon.us', 'beauty of joseon': 'beautyofjoseon.com',
    'rhode': 'www.rhodeskin.com', 'color wow': 'colorwowhair.com', 'gisou': 'www.gisou.com', 'byoma': 'byoma.com',
    'goli': 'goli.com', 'mario badescu': 'www.mariobadescu.com', 'skin1004': 'skin1004.com', 'celimax': 'celimax.com',
    'tocobo': 'tocobo.us', 'dr. althea': 'dr-althea.com', 'panoxyl': 'panoxyl.com', 'sol de janeiro': 'soldejaneiro.com',
}

def por_tienda(q):
    for marca, dom in TIENDAS.items():
        if q.lower().startswith(marca):
            try:
                j = json.loads(get('https://' + dom + '/search/suggest.json?' + urllib.parse.urlencode({'q': q[len(marca):].strip(), 'resources[type]': 'product', 'resources[limit]': 3})))
                return [p.get('image') or (p.get('featured_image') or {}).get('url') for p in j['resources']['results']['products'] if p.get('image') or p.get('featured_image')]
            except Exception as e:
                print('   tienda', dom, e)
    return []

BUENOS = ('m.media-amazon.com', 'images-na.ssl-images-amazon.com', 'target.scene7.com', 'i5.walmartimages.com',
          'sephora.com', 'ulta.com', 'theordinary.com', 'deciem', 'cdn.shopify.com', 'lookfantastic', 'cultbeauty', 'boots.com')
MALOS = ('shopee', 'lazada', 'facebook', 'fbcdn', 'instagram', 'pinimg', 'tiktok', 'youtube', 'aliexpress', 'alicdn',
         'ebay', 'reddit', 'blogspot', 'wordpress', 'mercadolibre', 'tokopedia', 'daraz')

def por_bing(q):
    try:
        html = get('https://www.bing.com/images/search?' + urllib.parse.urlencode({'q': q, 'form': 'HDRSC2', 'first': 1}))
    except Exception as e:
        print('   bing', e); return []
    urls = [u for u in re.findall(r'murl&quot;:&quot;(https?://[^&]+?)&quot;', html) if not any(m in u.lower() for m in MALOS)]
    urls.sort(key=lambda u: 0 if any(b in u.lower() for b in BUENOS) else 1)
    return urls[:8]

fuentes = json.load(open(os.path.join(D, 'fuentes.json'), encoding='utf-8'))
buscar = fuentes.get('_buscar', {})
solo = set(fuentes.get('_soloBuscar', []))
origen_p = os.path.join(D, 'origen.json')
origen = json.load(open(origen_p)) if os.path.exists(origen_p) else {}
faltan = []
for pid, urls in fuentes.items():
    if pid.startswith('_') or os.path.exists(os.path.join(D, pid + '.webp')): continue
    ok = False
    for u in ([] if pid in solo else urls):
        for c in candidatos(u)[:4]:
            try:
                guardar(pid, c); print('OK', pid, '<-', c); origen[pid] = c; ok = True; break
            except Exception as e:
                print('   falla', c, e)
        if ok: break
    if not ok and pid in buscar and pid not in fuentes.get('_sinFotoBuena', []):
        for c in ([] if pid in solo else por_tienda(buscar[pid])[:2]) + por_bing(buscar[pid] + (' amazon' if pid in solo else '')):
            try:
                guardar(pid, c); print('OK*', pid, '<-', c); origen[pid] = c; ok = True; break
            except Exception as e:
                print('   falla', c, e)
    if not ok: faltan.append(pid); print('FALTA', pid)
ids = sorted(f[:-5] for f in os.listdir(D) if f.endswith('.webp'))
json.dump(ids, open(os.path.join(D, 'index.json'), 'w'))
json.dump(faltan, open(os.path.join(D, 'faltan.json'), 'w'))
json.dump(origen, open(origen_p, 'w'), indent=1)
print(len(ids), 'fotos;', len(faltan), 'faltan')
