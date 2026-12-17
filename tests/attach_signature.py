"""Attach the locally created signature. The CLI verifies it in the index step."""
import json
from pathlib import Path
from zipfile import ZipFile

sig = Path('.github/release-signature.json').read_bytes()
identity = json.loads(sig)
assert identity['publisher'] == 'yuhanggit'
[package] = Path('dist').glob('*.oiplugin')
with ZipFile(package, 'a') as archive:
    assert 'SIGNATURE.json' not in archive.namelist()
    archive.writestr('SIGNATURE.json', sig)
publisher = dict(id=identity['publisher'], name='YuHangGit', keys=[dict(key=identity['key'])])
Path('dist/index.json').write_text(json.dumps(dict(format=1, publishers=[publisher])))
