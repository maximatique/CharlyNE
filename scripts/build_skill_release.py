#!/usr/bin/env python3
from pathlib import Path
import gzip
import json
import shutil
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'src/skill'
KB = ROOT / 'src/kb'
IDENTITY = 'charly-coach-militant-ne'
MANIFEST_FILE = 'charly_kb_manifest.json'
MANIFEST = json.loads((KB / MANIFEST_FILE).read_bytes())
VERSION = 'v' + MANIFEST['release_version']
RELEASE = ROOT / 'releases' / VERSION
FIXED = (2026, 12, 6, 0, 0, 0)
SKILL_FILES = ('SKILL.md', 'README.md', 'agents/openai.yaml',
               'references/author.md', 'references/socle.md')


def kb_files():
    stable = MANIFEST['stable']['files']
    live = MANIFEST['live']
    names = [*stable, MANIFEST_FILE, live['registry'], live['instructions']]
    return {
        name: gzip.decompress((KB / (name + '.gz')).read_bytes())
        if name == 'charly_knowledge.jsonl' else (KB / name).read_bytes()
        for name in names
    }


def write_zip(path, root, files):
    with zipfile.ZipFile(path, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(f'{root}/{name}', FIXED)
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def main():
    RELEASE.mkdir(parents=True, exist_ok=True)
    files = {name: (SKILL / name).read_bytes() for name in SKILL_FILES}
    files.update({f'references/kb/{name}': data for name, data in kb_files().items()})
    write_zip(RELEASE / 'skill.zip', IDENTITY, files)
    del files['agents/openai.yaml']
    write_zip(RELEASE / 'charly-claude-skill.zip', IDENTITY, files)
    shutil.copyfile(RELEASE / 'skill.zip', ROOT / 'skill.zip')


if __name__ == '__main__':
    main()
