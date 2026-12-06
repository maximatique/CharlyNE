#!/usr/bin/env python3
from hashlib import sha256
import json
from pathlib import PurePosixPath
import re
import zipfile

from build_project_releases import PLATFORMS
from build_skill_release import (
    IDENTITY, KB, MANIFEST, MANIFEST_FILE, RELEASE, ROOT, SKILL, SKILL_FILES, VERSION, kb_files,
)

AUTHOR = 'Maximatique - Bureau NÉ 13 - Aix en Provence'
NOTICE = 'Initiative indépendante de soutiens. Ce site ne dépend ni de Nouvelle Énergie ni de David Lisnard.'
ALIASES = ['@charlyné', 'CoachNé', 'Lisnardassistant', 'assitantné', 'Charlyne', 'coachmilitant']
SOURCE_ROOT = 'https://www.unenouvelleenergie.fr/'
SOURCES = {
    'LIVE-AGENDA': ('active', 'agenda', 'agenda/'),
    'LIVE-ACTUALITES': ('active', 'actualites', 'actualites/'),
    'LIVE-MEDIAS': ('active', 'medias', 'actualites/dans-les-medias/'),
    'LIVE-AGENDA-JSON': ('standby', 'agenda', 'agenda.json'),
    'LIVE-AGENDA-ICS': ('standby', 'agenda', 'agenda.ics'),
    'LIVE-ADHERENTS': ('standby', 'adherents', 'donnees/adherents.json'),
    'LIVE-ADHERENTS-HISTORIQUE': ('standby', 'adherents', 'donnees/adherents/historique.json'),
}


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def parse_json(data):
    def unique_keys(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), f'Duplicate JSON key in {pairs}')
        return result

    return json.loads(data, object_pairs_hook=unique_keys)


def parse_jsonl(data):
    return [parse_json(line) for line in data.splitlines() if line.strip()]


def ids(rows, key='i'):
    result = {row[key] for row in rows}
    require(len(result) == len(rows) and all(isinstance(item, str) and item for item in result),
            f'Duplicate or invalid IDs under key {key}')
    return result


def verify_kb(files):
    stable = MANIFEST['stable']
    with zipfile.ZipFile(ROOT / 'releases/v1.4.0/skill.zip') as archive:
        prefix = f'{IDENTITY}/references/kb/'
        baseline_files = {name.removeprefix(prefix) for name in archive.namelist()
                          if name.startswith(prefix)} - {MANIFEST_FILE}
        require(stable['version'] == '1.4.0' and set(stable['files']) == baseline_files
                and len(stable['files']) == len(baseline_files), 'Invalid STABLE manifest')
        for name in baseline_files:
            require(archive.read(prefix + name) == files[name], f'STABLE changed: {name}')
        baseline = parse_json(archive.read(prefix + MANIFEST_FILE))

    manifest = parse_json(files[MANIFEST_FILE])
    expected = dict(product=IDENTITY, canonical_skill_name=IDENTITY, display_name='CharlyNé',
                    display_name_required='CharlyNé', primary_handle='@charly', aliases=ALIASES,
                    author=AUTHOR, independence_notice=NOTICE, release_version='1.5.0',
                    spec_version='1.5', ontology_version=baseline['ontology_version'],
                    upgrade_identity_stable=True)
    require(all(manifest[key] == value for key, value in expected.items()), 'Invalid KB manifest')
    require(manifest['excluded_release_scope_ids'] == baseline['excluded_release_scope_ids']
            and manifest['knowledge_excluded_arbitration'] == baseline['knowledge_excluded_arbitration'],
            'Changed runtime exclusions')
    live = manifest['live']
    require(live['enabled'] is True and live['mode'] == 'native-web-on-demand'
            and live['registry'] == 'charly_live_sources.json'
            and live['instructions'] == 'charly_live.md', 'Invalid LIVE manifest')
    legacy = live['legacy']
    require(legacy['state'] == 'retired'
            and all(legacy[key] == baseline['live'][key]
                    for key in ('manifest_file_id', 'manifest_url', 'root_url')),
            'Invalid historical LIVE references')
    registry = parse_json(files[live['registry']])
    require(registry['schema_version'] == '1.0'
            and registry['release_version'] == manifest['release_version']
            and registry['timezone'] == live['timezone'] == 'Europe/Paris',
            'Invalid source registry metadata')
    require(ids(registry['sources'], 'id') == set(SOURCES), 'Invalid LIVE source IDs')
    for row in registry['sources']:
        state, topic, path = SOURCES[row['id']]
        require((row['state'], row['topic'], row['url'], row['origin'])
                == (state, topic, SOURCE_ROOT + path, 'first_party'), f'Invalid LIVE source {row["id"]}')

    schema = parse_json(files['charly_schema.json'])
    require(schema['product'] == IDENTITY and schema['display_name'] == 'CharlyNé', 'Invalid schema identity')
    knowledge = parse_jsonl(files['charly_knowledge.jsonl'])
    relations = parse_jsonl(files['charly_relations.jsonl'])
    sources = parse_jsonl(files['charly_sources.jsonl'])
    competences = parse_jsonl(files['charly_competences.jsonl'])
    counts = dict(runtime_active=len(knowledge), relations_runtime=len(relations),
                  sources=len(sources), competences_active=len(competences))
    require(all(count == manifest[key] == baseline[key] for key, count in counts.items()), 'Invalid KB counts')
    knowledge_ids, source_ids = ids(knowledge), ids(sources)
    ids(competences)
    require(not source_ids.intersection(SOURCES), 'STABLE and LIVE source IDs collide')
    require(not knowledge_ids.intersection(manifest['excluded_release_scope_ids']), 'Excluded ID present')
    require(all(set(row['src']) <= source_ids for row in knowledge), 'Unresolved knowledge sources')
    require(all(set(row['k']) <= knowledge_ids for row in competences), 'Unresolved competence references')
    relation_keys = set()
    for row in relations:
        require({row['a'], row['b']} <= knowledge_ids, f'Unresolved relation endpoint: {row}')
        require(set(row['src']) <= source_ids, f'Unresolved relation source: {row}')
        relation_keys.add('|'.join((row['a'], row['b'], row['r'])))
    require(len(relation_keys) == len(relations)
            and relation_keys == set(parse_json((KB / 'charly_relation_keys_v1.4.0.json').read_bytes())),
            'Relation types, endpoints or duplicates differ from v1.4.0')

    reference_tests = parse_jsonl((ROOT / 'tests/reference_tests.jsonl').read_bytes())
    ids(reference_tests, 'id')
    require(all(set(row['expected_ids']) <= knowledge_ids for row in reference_tests),
            'Unresolved reference-test IDs')
    for path in KB.glob('*_patch_v1.4.0.jsonl'):
        parse_jsonl(path.read_bytes())
    return counts, len(reference_tests)


def verify_zip(platform, filename, root, kb_path, other_files, files):
    path = RELEASE / filename
    prefix = PurePosixPath(root)
    expected = {str(prefix / name) for name in other_files}
    expected.update(str(prefix / kb_path / name) for name in files)
    with zipfile.ZipFile(path) as archive:
        require(archive.testzip() is None, f'Corrupt member in {filename}')
        require(len(archive.namelist()) == len(expected) and set(archive.namelist()) == expected,
                f'Unexpected, duplicate or unsafe entries in {filename}')
        for name, data in files.items():
            require(archive.read(str(prefix / kb_path / name)) == data, f'KB mismatch in {filename}: {name}')

        entry = 'SKILL.md' if kb_path == 'references/kb' else 'INSTRUCTIONS.md'
        instructions = archive.read(str(prefix / entry)).decode()
        for value in (IDENTITY, 'CharlyNé', '@charly', *ALIASES, AUTHOR, NOTICE):
            require(value in instructions, f'Missing identity or attribution in {filename}: {value}')
        if entry == 'SKILL.md':
            frontmatter = instructions.split('---', 2)[1]
            require(re.findall(r'^name: (\S+)$', frontmatter, flags=re.MULTILINE) == [IDENTITY],
                    f'Invalid Agent Skills identity in {filename}')
            description = re.findall(r'^description: "(.+)"$', frontmatter, flags=re.MULTILINE)
            require(len(description) == 1 and len(description[0]) <= 1024, 'Invalid Skill description')
            for name in other_files:
                require(archive.read(str(prefix / name)) == (SKILL / name).read_bytes(),
                        f'Skill source mismatch: {name}')
        else:
            require(files[MANIFEST['live']['instructions']].decode().strip() in instructions,
                    f'Missing shared LIVE policy in {filename}')
    data = path.read_bytes()
    return dict(platform=platform, file=filename, sha256=sha256(data).hexdigest(),
                size_bytes=len(data), entries=len(expected))


def main():
    files = kb_files()
    counts, reference_count = verify_kb(files)
    packages = [
        verify_zip('skill', 'skill.zip', IDENTITY, 'references/kb', SKILL_FILES, files),
        verify_zip('claude-skill', 'charly-claude-skill.zip', IDENTITY, 'references/kb',
                   [name for name in SKILL_FILES if name != 'agents/openai.yaml'], files),
    ]
    for platform in PLATFORMS:
        root = f'charly-{platform}-project'
        packages.append(verify_zip(platform, root + '.zip', root, 'kb',
                                   ('INSTRUCTIONS.md', 'README.md'), files))
    require([package['platform'] for package in packages] == MANIFEST['distributions'],
            'Distribution manifest does not match the ZIP set')
    require((ROOT / 'skill.zip').read_bytes() == (RELEASE / 'skill.zip').read_bytes(),
            'Root skill.zip differs from the release Skill')

    report = dict(release=VERSION, status='PASS', scope='offline artifact and knowledge integrity',
                  stable_version=MANIFEST['stable']['version'], spec_version=MANIFEST['spec_version'],
                  ontology_version=MANIFEST['ontology_version'], **counts,
                  reference_test_ids_resolved=reference_count, active_live_sources=3,
                  standby_live_sources=4, packages=packages,
                  shared_kb_hashes={name: sha256(data).hexdigest() for name, data in files.items()})
    for filename, payload in [('project-validation-report.json', report),
                              ('skill-validation-report.json', {**report, 'packages': packages[:2]})]:
        (RELEASE / filename).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n',
                                        encoding='utf-8')
    print(f'{VERSION}: PASS — {len(packages)} ZIP, 8 fichiers de KB communs, {reference_count} références résolues')


if __name__ == '__main__':
    main()
