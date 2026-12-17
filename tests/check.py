"""Run from any directory with Python 3.11+."""
import json
import re
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = tomllib.loads((root / 'plugin.toml').read_text())
assert set(manifest['contributes']) == {'themes'}
assert 'wasm' not in manifest and 'capabilities' not in manifest
themes = {}
files = set()
for entry in manifest['contributes']['themes']:
    pair = []
    for field in ('path', 'editor-scheme'):
        path = (root / entry[field]).resolve()
        assert path.parent == root / 'themes' and path not in files
        files.add(path)
        pair.append(json.loads(path.read_text()))
    theme, scheme = pair
    key = theme['id']
    assert key not in themes and theme['kind'] == 'dark'
    assert theme['name'] == scheme['name']
    ui, editor = theme['tokens'], scheme['tokens']
    assert not ui.keys() & editor.keys()
    assert len(ui) == 128 and len(editor) == 151
    for token, value in (ui | editor).items():
        assert re.fullmatch(r'--[a-z0-9-]{1,62}', token)
        assert re.fullmatch(r'#[0-9a-f]{6,8}|underline wavy #[0-9a-f]{6}|\d+px|400|700|normal|none|inherit|transparent', value), (key, token, value)
    assert ui['--bg-editor'] == '#282c34'
    islands = 'islands' in key
    assert ui['--island-radius'] == ('10px' if islands else '0px')
    assert ui['--island-gap'] == ('5px' if islands else '0px')
    assert editor['--syn-keyword'] == ('#d55fde' if 'vivid' in key else '#c678dd')
    assert editor['--syn-string'] == ('#89ca78' if 'vivid' in key else '#98c379')
    custom = key == 'one-dark-custom'
    assert editor['--syn-comment'] == editor['--syn-doc-comment'] == ('#3cb371' if custom else '#5c6370')
    assert editor['--bg-matched-brace'] == ('#3b514d' if custom else '#515a6b')
    assert editor['--matched-brace-weight'] == ('700' if custom else '400')
    themes[key] = (ui, editor)
assert files == set((root / 'themes').glob('*.json'))
assert set(themes) == {'one-dark', 'one-dark-islands', 'one-dark-vivid', 'one-dark-vivid-islands', 'one-dark-custom'}
for base in ('one-dark', 'one-dark-vivid'):
    assert themes[base][1] == themes[base + '-islands'][1]
assert themes['one-dark'][0] == themes['one-dark-custom'][0]
print('5 themes and 5 editor schemes passed')
