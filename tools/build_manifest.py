from pathlib import Path
import hashlib, json
root = Path(__file__).resolve().parents[1]
exts = {'.mid', '.midi', '.kar'}
files = []
for p in sorted((root / 'library').rglob('*')):
    if p.is_file() and p.suffix.lower() in exts:
        files.append({'path': p.relative_to(root).as_posix(), 'name': p.stem,
                      'size': p.stat().st_size, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()})
(root / 'manifest.json').write_text(json.dumps({'schema': 1, 'branch': 'main', 'root': 'library',
    'count': len(files), 'files': files}, ensure_ascii=False, indent=1), encoding='utf-8')
print(f'indexed {len(files)} songs')
