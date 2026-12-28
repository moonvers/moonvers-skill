"""Build local release assets in a new directory. No network or publication."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent


def archive(path, files):
    with zipfile.ZipFile(path, 'x') as package:
        for name, data in sorted(files.items()):
            if not name.startswith(('moonvers/', 'moonvers-skill-kit/')) or '..' in Path(name).parts or name.startswith('/'):
                raise ValueError(f'Unexpected archive path: {name}')
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = (0o100755 if name.endswith('.sh') else 0o100644) << 16
            package.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as package:
        if package.testzip() or {n: package.read(n) for n in package.namelist()} != files:
            raise ValueError('Archive round trip failed')


def build(destination):
    revision = (ROOT / 'VERSION').read_text().strip()
    if not re.fullmatch(r'r[0-9]+', revision):
        raise ValueError('Invalid revision')
    if f'revision {revision},' not in (ROOT / 'moonvers/SKILL.md').read_text():
        raise ValueError('Skill and VERSION differ')
    subprocess.run(['node', '--test', 'test/distribution.test.mjs'], cwd=ROOT, check=True)
    names = subprocess.check_output(['git', 'ls-files', '-z', 'moonvers/'], cwd=ROOT)
    skill = {}
    for name in filter(None, names.decode().split('\0')):
        source = ROOT / name
        copy = ROOT / 'skills' / name
        if source.is_symlink() or copy.is_symlink() or source.read_bytes() != copy.read_bytes():
            raise ValueError(f'Distribution mismatch: {name}')
        skill[name] = source.read_bytes()
    paths = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    roots = {'moonvers', 'skills', 'dist', 'assets', 'test'}
    for name in paths:
        if not name or name.startswith('.') or '/' not in name:
            continue
        if name.split('/')[0] not in roots:
            raise ValueError(f'Unrecognized package directory: {name}')
    if 'moonvers/SKILL.md' not in skill:
        raise ValueError('No tracked Skill source')
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['node', 'build.mjs', 'kit', tmp], cwd=ROOT, check=True)
        root = Path(tmp) / 'moonvers-skill-kit'
        kit = {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob('*') if p.is_file()}
    kit.update(skill)
    destination.mkdir()
    archive(destination / f'moonvers-skill-{revision}.skill', skill)
    archive(destination / f'moonvers-skill-kit-{revision}.zip',
            {'moonvers-skill-kit/' + k: v for k, v in kit.items()})
    (destination / f'moonvers-guide-{revision}.md').write_bytes(kit['moonvers-guide.md'])


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python3 package-release.py NEW_DIRECTORY')
    build(Path(sys.argv[1]))
