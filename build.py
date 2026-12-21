# Reconstruit les images du site (stockées en texte base64) avant publication.
import base64, glob, os, re
os.makedirs('img', exist_ok=True)
parts = {}
for p in glob.glob('img-src/*.b64.*'):
    name, idx = re.match(r'img-src/(.+)\.b64\.(\d+)$', p).groups()
    parts.setdefault(name, []).append((int(idx), p))
for name, lst in parts.items():
    data = ''.join(open(p).read().strip() for _, p in sorted(lst))
    open(os.path.join('img', name), 'wb').write(base64.b64decode(data))
    print('image', name)
