import json, pathlib, shutil, re
root = pathlib.Path(__file__).resolve().parent.parent
out = root / '_site'
out.mkdir(exist_ok=True)
shutil.copy2(root / 'index.html', out / 'index.html')
series_list = []
for folder in sorted((root / 'collections').iterdir()):
    if not folder.is_dir():
        continue
    config = folder / 'collection.json'
    if not config.is_file():
        continue
    data = json.loads(config.read_text())
    def asset(filename):
        path = pathlib.Path(filename)
        if path.name != filename or path.suffix.lower() not in {'.jpeg', '.jpg', '.png', '.webp'} or not (folder / path).is_file():
            raise ValueError(f'Invalid or missing image: {folder.name}/{filename}')
        dest = out / 'collections' / folder.name / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(folder / path, dest)
        return dest.relative_to(out).as_posix()
    normal = data['characters']
    if not normal:
        raise ValueError(f'No regular characters: {folder.name}')
    secrets = sorted(p for p in folder.iterdir() if p.is_file() and re.fullmatch(r'secret(?:-[1-9][0-9]*)?', p.stem.lower()) and p.suffix.lower() in {'.jpeg','.jpg','.png','.webp'})
    if len({p.stem.lower() for p in secrets}) != len(secrets):
        raise ValueError(f'Duplicate secret identifiers: {folder.name}')
    n = len(normal)
    characters = []
    for i, c in enumerate(normal):
        if pathlib.Path(c['image']).stem.lower() == 'box' or re.fullmatch(r'secret(?:-[1-9][0-9]*)?', pathlib.Path(c['image']).stem.lower()):
            raise ValueError('Reserved image name in regular lineup')
        characters.append(dict(id=f'character-{i+1}', name=c['name'], image=asset(c['image']), weight=71*len(secrets) if secrets else 1))
    for p in secrets:
        key = p.stem.lower()
        name = data.get('secretNames', {}).get(key, data.get('secretName', 'Secret' if len(secrets)==1 else key.replace('-', ' ').title()))
        characters.append(dict(id=key, name=name, image=asset(p.name), weight=n, isSecret=True))
    boxes = [p for p in folder.iterdir() if p.is_file() and p.stem.lower() == 'box' and p.suffix.lower() in {'.jpeg','.jpg','.png','.webp'}]
    if len(boxes) != 1:
        raise ValueError(f'Expected exactly one box image: {folder.name}')
    series_list.append(dict(id=folder.name, name=data['name'], box=asset(boxes[0].name), characters=characters))
if not series_list:
    raise ValueError('No collections found')
(out / 'collections.json').write_text(json.dumps(series_list, ensure_ascii=False, indent=2))

# Generate a versioned offline cache from the complete deployed collection set.
import hashlib
shutil.copy2(root / 'manifest.webmanifest', out / 'manifest.webmanifest')
shutil.copy2(root / 'icon.svg', out / 'icon.svg')
assets = sorted(p for p in out.rglob('*') if p.is_file() and p.name != 'sw.js')
digest = hashlib.sha256()
for p in assets:
    digest.update(p.relative_to(out).as_posix().encode())
    digest.update(p.read_bytes())
urls = ['./', *['./' + p.relative_to(out).as_posix() for p in assets]]
worker = (root / 'sw.js').read_text().replace('__CACHE_VERSION__', digest.hexdigest()[:20]).replace('__ASSET_LIST__', json.dumps(urls))
(out / 'sw.js').write_text(worker)
