"""ينسخ صور المنتجات من Supabase إلى images/products. ويحفظ نسخة احتياطية من المنتجات في backup/. لا يحذف شيئاً ولا يعدّل القاعدة."""
import json, pathlib, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = (ROOT / 'config.js').read_text(encoding='utf-8')
URL = re.search(r"url:\s*'([^']+)'", cfg)[1].rstrip('/')
KEY = re.search(r"key:\s*'([^']+)'", cfg)[1]
BASE = URL + '/storage/v1/object/public/products/'
SAFE = re.compile(r'[A-Za-z0-9_-]+\.(webp|jpe?g|png)')
LIMIT = 3_000_000


def get(url, headers=None):
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=30) as r:
        return r.read(LIMIT + 1)


def is_image(b):
    return b[:3] == b'\xff\xd8\xff' or b[:8] == b'\x89PNG\r\n\x1a\n' or (b[:4] == b'RIFF' and b[8:12] == b'WEBP')


def save(url, dest):
    data = get(url)
    if len(data) > LIMIT or not is_image(data):
        raise ValueError('not an image, or too large')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)


jobs = [(BASE + 'site/hero.jpg', ROOT / 'images/hero.jpg')]
rows = json.loads(get(URL + '/rest/v1/products?select=image_url,extra_images&active=eq.true', {'apikey': KEY, 'Authorization': 'Bearer ' + KEY}))
for u in [u or '' for row in rows for u in [row['image_url'], *(row['extra_images'] or [])]]:
    name = u[len(BASE):] if u.startswith(BASE) else ''
    if SAFE.fullmatch(name):
        jobs.append((u, ROOT / 'images/products' / name))


def fetch(job):
    try:
        save(*job)
        return True
    except Exception as e:
        print('failed:', job[1].name, e)
        return False


# نسخة احتياطية من المنتجات والإعدادات المعروضة للزبائن (بيانات عامة أصلاً). لا طلبات ولا أسماء زبائن هنا.
def backup(table, order):
    global backup_ok
    try:
        with urllib.request.urlopen(urllib.request.Request(f'{URL}/rest/v1/{table}?select=*&order={order}', headers={'apikey': KEY, 'Authorization': 'Bearer ' + KEY}), timeout=30) as r:
            data = json.loads(r.read())
        if not data:
            raise ValueError('empty')
        out = ROOT / 'backup' / f'{table}.json'
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'backup {table}={len(data)}')
    except Exception as e:
        backup_ok = False
        print('backup failed:', table, e)


backup_ok = True
backup('products', 'id')
backup('settings', 'id')

with ThreadPoolExecutor(8) as pool:
    results = list(pool.map(fetch, [j for j in jobs if not j[1].exists()]))
new, failed = results.count(True), results.count(False)
print(f'products={len(rows)} new={new} failed={failed}')
sys.exit(1 if (failed and not new) or not backup_ok else 0)
