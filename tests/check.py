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
cases = sorted((skill / 'references').glob('case-*.md'))
assert len(cases) >= 10
readme = (root / 'README.md').read_text(encoding='utf8')
for file in cases:
    content = file.read_text(encoding='utf8')
    assert file.name in body and file.name in readme, file
    assert '](https://' in content, file
    for section in ['Observed', 'Adapt', 'Trade-off', 'Verify']:
        assert f'## {section}' in content, (file, section)
for file in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf8')):
        if link.startswith(('https://', '#')):
            continue
        target = (file.parent / link.split('#')[0]).resolve()
        assert target.is_file(), (file, link)
        assert target.is_relative_to(skill if skill in file.parents else root), link
for file in skill.rglob('*'):
    if file.is_file() and file.name != 'SKILL.md':
        assert str(file.relative_to(skill)) in body, file
print(f'{name} · {len(cases)} indexed studies · metadata and local links OK')
