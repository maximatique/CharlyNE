#!/usr/bin/env python3
from build_skill_release import MANIFEST, RELEASE, ROOT, VERSION, kb_files, write_zip

PROJECT = ROOT / 'src/project'
PLATFORMS = {
    'chatgpt': ('CHATGPT_INSTRUCTIONS.md', 'Projet ChatGPT'),
    'claude': ('CLAUDE.md', 'Projet Claude'),
    'gemini': ('GEMINI_INSTRUCTIONS.md', 'Gem Gemini'),
    'universal': (None, 'assistant compatible Markdown'),
}


def package_readme(target):
    return f"""# CharlyNé — {target}

Release {VERSION} LIVE. KB STABLE {MANIFEST['stable']['version']}.

1. Décompresser l’archive.
2. Créer le projet, le Gem ou l’assistant de destination.
3. Copier `INSTRUCTIONS.md` dans les instructions de la plateforme.
4. Ajouter le contenu du dossier `kb/` aux fichiers de connaissance, en conservant les noms. Si l’importeur filtre les extensions, fournir ces mêmes fichiers en contexte à l’assistant.
5. Pour les demandes récentes, utiliser la navigation web native disponible sur la plateforme.

Handle `{MANIFEST['primary_handle']}`. Alias {', '.join(MANIFEST['aliases'])}.

{MANIFEST['author']}

{MANIFEST['independence_notice']}
"""


def main():
    RELEASE.mkdir(parents=True, exist_ok=True)
    knowledge = kb_files()
    files = {f'kb/{name}': data for name, data in knowledge.items()}
    common = (PROJECT / 'COMMON_INSTRUCTIONS.md').read_text(encoding='utf-8').strip()
    live = knowledge[MANIFEST['live']['instructions']].decode('utf-8').strip()
    for platform, (adapter_name, target) in PLATFORMS.items():
        adapter = ((PROJECT / adapter_name).read_text(encoding='utf-8').strip()
                   if adapter_name else
                   '# Adaptateur Universal Markdown\n\nUtiliser la navigation native si disponible.')
        name = f'charly-{platform}-project'
        files['INSTRUCTIONS.md'] = f'{common}\n\n{live}\n\n{adapter}\n'.encode('utf-8')
        files['README.md'] = package_readme(target).encode('utf-8')
        write_zip(RELEASE / f'{name}.zip', name, files)


if __name__ == '__main__':
    main()
