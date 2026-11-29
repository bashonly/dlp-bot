from __future__ import annotations

import typing

DEFAULT_HEAD_OWNER = 'dlp-bot'

DEFAULT_HEAD_BRANCHES = {
    'actions': 'bot/update-actions',
    'astring': 'bot/update-astring',
    'dependencies': 'bot/update-dependencies',
    'ejs': 'bot/update-ejs',
    'ejs-python': 'bot/update-python-dependencies',
    'meriyah': 'bot/update-meriyah',
    'protobug': 'bot/update-protobug',
    'user-agent': 'bot/update-user-agent',
}

SERVICED_REPOS: dict[str, dict[str, typing.Any]] = {
    'yt-dlp': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'yt-dlp',
        'default_branch': 'master',
        'commit_prefix': '[{category}] ',
        'commit_addendum': 'Authored by: {username}',
        'services': ['actions', 'dependencies', 'ejs', 'protobug', 'user-agent'],
    },
    'ejs': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'ejs',
        'default_branch': 'main',
        'commit_prefix': None,
        'commit_addendum': None,
        'services': ['actions', 'astring', 'dependencies', 'meriyah'],
    },
    'ejs[python]': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'ejs',
        'default_branch': 'main',
        'commit_prefix': None,
        'commit_addendum': None,
        'services': ['ejs-python'],
        'duplicate': True,
    },
    'protobug': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'protobug',
        'default_branch': 'main',
        'commit_prefix': None,
        'commit_addendum': None,
        'services': ['actions', 'dependencies'],
    },
    'Pyinstaller-Builds': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'Pyinstaller-Builds',
        'default_branch': 'master',
        'commit_prefix': None,
        'commit_addendum': None,
        'services': ['actions', 'dependencies'],
    },
    'manylinux-shared': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'manylinux-shared',
        'default_branch': 'master',
        'commit_prefix': None,
        'commit_addendum': None,
        'services': [],
    },
    'dlp-bot': {
        'forge': 'github',
        'owner': 'yt-dlp',
        'repo': 'dlp-bot',
        'default_branch': 'main',
        'commit_prefix': None,
        'commit_addendum': None,
        'services': ['actions', 'dependencies'],
    },
}

GIT_FORGE = 'github'

GIT_FORGES: dict[str, dict[str, typing.Any]] = {
    'github': {
        'remote_url_templates': {
            'ssh': 'git@github.com:{owner}/{repo}.git',
            'https': 'https://github.com/{owner}/{repo}.git',
        },
        'workflows_directory': '.github/workflows',
    },
    'codeberg': {
        'remote_url_templates': {
            'ssh': 'git@codeberg.org:{owner}/{repo}.git',
            'https': 'https://codeberg.org/{owner}/{repo}.git',
        },
        'workflows_directory': '.forgejo/workflows',
    },
}

# XXX: keep 'pyinstaller[*]' keys in sync with bot.deps.yt_dlp.PYINSTALLER_BUILDS_TARGETS values
PYTHON_PACKAGES: dict[str, dict[str, str]] = {
    'deno': {
        'owner': 'denoland',
        'repo': 'deno',
        'changelog_name': 'Releases.md',
        'changelog_url': 'https://github.com/denoland/deno/blob/main/Releases.md',
    },
    'hatchling': {
        'owner': 'pypa',
        'repo': 'hatch',
        'tag_prefix': 'hatchling-v',
        'changelog_name': 'history',
        'changelog_url': 'https://hatch.pypa.io/dev/history/hatchling/',
    },
    'mutagen': {
        'owner': 'quodlibet',
        'repo': 'mutagen',
        'tag_prefix': 'release-',
        'changelog_name': 'changelog.html',
        'changelog_url': 'https://mutagen.readthedocs.io/en/latest/changelog.html',
    },
    'protobug': {
        'owner': 'yt-dlp',
        'repo': 'protobug',
    },
    'pycparser': {
        'owner': 'eliben',
        'repo': 'pycparser',
        'tag_prefix': 'release_v',
        'changelog_name': 'releases',
        'changelog_url': 'https://github.com/eliben/pycparser/releases',
    },
    'pycryptodomex': {
        'owner': 'Legrandin',
        'repo': 'pycryptodome',
        'tag_prefix': 'v',
        'tag_suffix': 'x',
        'changelog_name': 'changelog',
        'changelog_url': 'https://www.pycryptodome.org/src/changelog',
    },
    'pyinstaller[win_amd64]': {
        'owner': 'pyinstaller',
        'repo': 'pyinstaller',
        'changelog_name': 'CHANGES.html',
        'changelog_url': 'https://pyinstaller.org/en/stable/CHANGES.html',
    },
    'pyinstaller[win32]': {
        'owner': 'pyinstaller',
        'repo': 'pyinstaller',
        'changelog_name': 'CHANGES.html',
        'changelog_url': 'https://pyinstaller.org/en/stable/CHANGES.html',
        # PyInstaller>=6.22.1 causes significant problems with yt-dlp_x86.exe
        # and we'll soon no longer be able to build our own PYI bootloaders for win32,
        # so pin to to this wheel until we drop support for that platform entirely
        'browser_download_url': 'https://github.com/yt-dlp/Pyinstaller-Builds/releases/download/2026.08.19.215425/pyinstaller-6.22.0-py3-none-win32.whl',
        'digest': 'sha256:c339eb81fb6158815b7d3c9d81dc6aaad1de974b81ddd91ecfced045f8b27f5e',
    },
    'pyinstaller[win_arm64]': {
        'owner': 'pyinstaller',
        'repo': 'pyinstaller',
        'changelog_name': 'CHANGES.html',
        'changelog_url': 'https://pyinstaller.org/en/stable/CHANGES.html',
    },
    'yt-dlp-ejs': {
        'owner': 'yt-dlp',
        'repo': 'ejs',
    },
}

NPM_PACKAGES: dict[str, dict[str, str]] = {
    # no tags on GH
    'bun-types': {},
    '@types/bun': {},
    '@types/deno': {},
    '@types/esrecurse': {},
    '@types/node': {},
    '@types/react': {},
    # eslint/js monorepo packages
    'eslint-scope': {
        'owner': 'eslint',
        'repo': 'js',
        'tag_prefix': 'eslint-scope-v',
    },
    'eslint-visitor-keys': {
        'owner': 'eslint',
        'repo': 'js',
        'tag_prefix': 'eslint-visitor-keys-v',
    },
    'espree': {
        'owner': 'eslint',
        'repo': 'js',
        'tag_prefix': 'espree-v',
    },
    'oxfmt': {
        'owner': 'oxc-project',
        'repo': 'oxc',
        'tag_prefix': 'oxfmt_v',
    },
    'oxlint': {
        'owner': 'oxc-project',
        'repo': 'oxc',
        'tag_prefix': 'oxlint_v',
    },
}

ACTIONS: dict[str, dict[str, typing.Any]] = {
    'actions/cache': {
        'owner': 'actions',
        'repo': 'cache',
        'default_branch': 'main',
        'action_slug': 'cache',
    },
    'actions/checkout': {
        'owner': 'actions',
        'repo': 'checkout',
        'default_branch': 'main',
        'action_slug': 'checkout',
    },
    'actions/create-github-app-token': {
        'owner': 'actions',
        'repo': 'create-github-app-token',
        'default_branch': 'main',
        'action_slug': 'create-github-app-token',
    },
    'actions/download-artifact': {
        'owner': 'actions',
        'repo': 'download-artifact',
        'default_branch': 'main',
        'action_slug': 'download-a-build-artifact',
    },
    'actions/setup-python': {
        'owner': 'actions',
        'repo': 'setup-python',
        'default_branch': 'main',
        'action_slug': 'setup-python',
    },
    'actions/upload-artifact': {
        'owner': 'actions',
        'repo': 'upload-artifact',
        'default_branch': 'main',
        'action_slug': 'upload-a-build-artifact',
    },
    'actions/setup-node': {
        'owner': 'actions',
        'repo': 'setup-node',
        'default_branch': 'main',
        'action_slug': 'setup-node-js-environment',
    },
    'astral-sh/ruff-action': {
        'owner': 'astral-sh',
        'repo': 'ruff-action',
        'default_branch': 'main',
        'action_slug': 'ruff-action',
    },
    'dataaxiom/ghcr-cleanup-action': {
        'owner': 'dataaxiom',
        'repo': 'ghcr-cleanup-action',
        'default_branch': 'main',
        'action_slug': 'ghcr-io-cleanup-action',
    },
    'denoland/setup-deno': {
        'owner': 'denoland',
        'repo': 'setup-deno',
        'default_branch': 'main',
        'action_slug': 'setup-deno',
    },
    'docker/login-action': {
        'owner': 'docker',
        'repo': 'login-action',
        'default_branch': 'master',
        'action_slug': 'docker-login',
    },
    'docker/setup-buildx-action': {
        'owner': 'docker',
        'repo': 'setup-buildx-action',
        'default_branch': 'master',
        'action_slug': 'docker-setup-buildx',
    },
    'docker/setup-qemu-action': {
        'owner': 'docker',
        'repo': 'setup-qemu-action',
        'default_branch': 'master',
        'action_slug': 'docker-setup-qemu',
    },
    # Not on marketplace
    'github/codeql-action': {
        'owner': 'github',
        'repo': 'codeql-action',
        'default_branch': 'main',
        'action_slug': None,
    },
    'oven-sh/setup-bun': {
        'owner': 'oven-sh',
        'repo': 'setup-bun',
        'default_branch': 'main',
        'action_slug': 'setup-bun',
    },
    'peter-evans/create-pull-request': {
        'owner': 'peter-evans',
        'repo': 'create-pull-request',
        'default_branch': 'main',
        'action_slug': 'create-pull-request',
    },
    'pnpm/action-setup': {
        'owner': 'pnpm',
        'repo': 'action-setup',
        'default_branch': 'master',
        'action_slug': 'setup-pnpm',
    },
    'pre-commit/action': {
        'owner': 'pre-commit',
        'repo': 'action',
        'default_branch': 'main',
        'action_slug': 'pre-commit',
    },
    'pypa/gh-action-pypi-publish': {
        'owner': 'pypa',
        'repo': 'gh-action-pypi-publish',
        'default_branch': 'unstable/v1',
        'action_slug': 'pypi-publish',
    },
    # Not on marketplace
    'wntrblm/nox': {
        'owner': 'wntrblm',
        'repo': 'nox',
        'default_branch': 'main',
        'action_slug': None,
    },
    # Not on marketplace
    'yt-dlp/rebase-upstream-action': {
        'owner': 'yt-dlp',
        'repo': 'rebase-upstream-action',
        'default_branch': 'master',
        'action_slug': None,
    },
    # Not on marketplace
    'yt-dlp/sanitize-comment': {
        'owner': 'yt-dlp',
        'repo': 'sanitize-comment',
        'default_branch': 'main',
        'action_slug': None,
    },
    'zizmorcore/zizmor-action': {
        'owner': 'zizmorcore',
        'repo': 'zizmor-action',
        'default_branch': 'main',
        'action_slug': 'zizmor-action',
    },
}

BOT_BEGIN_HTML_TAG = '<!-- BEGIN dlp-bot generated section -->'
BOT_END_HTML_TAG = '<!-- END dlp-bot generated section -->'

PULL_REQUEST_TEMPLATES: dict[str, str] = {
    'yt-dlp': """\
<details><summary>Template</summary>

### Before submitting a *pull request* you must attest to the following:
- [x] This pull request complies with yt-dlp's [**NO AI / NO LLM POLICY**](https://github.com/yt-dlp/yt-dlp/blob/master/CONTRIBUTING.md#no-ai--no-llm-policy)
- [x] I have skimmed through [contributing guidelines](https://github.com/yt-dlp/yt-dlp/blob/master/CONTRIBUTING.md#developer-instructions) including [yt-dlp coding conventions](https://github.com/yt-dlp/yt-dlp/blob/master/CONTRIBUTING.md#yt-dlp-coding-conventions)
- [x] I have [searched](https://github.com/yt-dlp/yt-dlp/search?q=is%3Apr&type=Issues) the tracker for similar pull requests

### In order to be accepted and merged into yt-dlp each piece of code must be in public domain or released under [Unlicense](http://unlicense.org/). Check those that apply and remove the others:
- [x] This pull request is the product of an automated tool written by the yt-dlp maintainers who release any resulting code under [Unlicense](http://unlicense.org/)

### What is the purpose of your *pull request*? Check those that apply and remove the others:
- [x] Automated maintenance

</details>
""",
}
