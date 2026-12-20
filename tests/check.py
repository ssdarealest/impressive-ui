"""Run with python3 tests/check.py from any directory. Standard library only."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / 'skills/impressive-ui'
entry = (skill / 'SKILL.md').read_text(encoding='utf8')
_, meta, body = entry.split('---', 2)
fields = dict(line.split(': ', 1) for line in meta.strip().splitlines())
name = fields['name']
assert name == skill.name and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', name) and len(name) <= 64
assert 1 <= len(fields['description']) <= 1024
assert len(body.splitlines()) < 500
refs = skill / 'references'
assert sorted(p.name for p in refs.iterdir()) == ['overall', 'products'], 'Split the reference library'
cases = list((refs / 'products').glob('*.md'))
cases.remove(refs / 'products/liner-theme.md')
assert len(cases) >= 16
examples = (skill / 'assets/examples.html').read_text(encoding='utf8')
routes = re.findall(r'<option value="([a-z-]+)" data-ref="([^"]+)" data-source="([^"]+)">', examples)
keys = sorted(key for key, _, _ in routes)
assert len(set(keys)) == len(keys)
assert sorted(re.findall(r'<article id="([a-z-]+)"', examples)) == keys
assert sorted(re.findall(r'<option value="([a-z-]+)"', examples)) == keys
ids = re.findall(r' id="([^"]+)"', examples)
assert len(ids) == len(set(ids))
readme = (root / 'README.md').read_text(encoding='utf8')
assert {refs / path for _, path, _ in routes} == {*cases, refs / 'overall/disclosure-navigation.md'}
for key, path, url in routes:
    file = refs / path
    content = file.read_text(encoding='utf8')
    assert f'../../assets/examples.html#{key})' in content, file
    assert path in body and path in readme, file
    assert url.startswith('https://') and f']({url})' in content, file
    if file in cases:
        visual = content.split('## Interaction', 1)[0]
        for term in ('Typography', 'Color', 'Spacing', 'Layout', 'Component', 'Motion'):
            assert term in visual, (file, term)
        assert re.search(r'#[a-fA-F0-9]{6}', visual) and 'px' in visual, file
        assert file.name in (refs / 'overall/visual-design.md').read_text(encoding='utf8'), file
for file in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf8')):
        if link.startswith(('https://', '#')):
            continue
        target = (file.parent / link.split('#')[0]).resolve()
        assert target.is_file() or target in {refs / 'overall', refs / 'products'}, (file, link)
        if target.name == 'examples.html' and '#' in link:
            assert link.split('#')[1] in keys, (file, link)
        assert target.is_relative_to(skill if skill in file.parents else root), link
for file in skill.rglob('*'):
    if file.is_file() and file.name != 'SKILL.md':
        assert file.relative_to(skill).as_posix() in body, file
print(f'{name} · {len(cases)} product studies · {len(routes)} interactive examples · metadata and local links OK')
