#!/usr/bin/env python3
"""Push the wangshi site to the main branch of ldtech007/wangshi via the
GitHub Contents API (custom.github gh.py helper).

Only files that differ from the branch are uploaded (compared by git blob
sha from the recursive tree). One commit per changed file. This helper
itself and node_modules/dist/.astro are never uploaded.

Usage: python3 scripts/push-main.py
"""
import base64
import hashlib
import json
import pathlib
import subprocess
import sys

REPO = 'ldtech007/wangshi'
BRANCH = 'main'
LOCAL = pathlib.Path(__file__).resolve().parent.parent
GH = pathlib.Path.home() / 'workspace/custom-connectors/custom.github/bin/gh.py'

ROOT_FILES = {
    'astro.config.mjs', 'package.json', 'package-lock.json',
    'tsconfig.json', 'README.md', '.gitignore',
}
DIRS = {'src', 'public', 'content', 'scripts', 'docs'}


def gh(method: str, path: str, body: dict | None = None) -> dict:
    args = ['python3', str(GH), method, path]
    inp = None
    if body is not None:
        args.append('-')
        inp = json.dumps(body)
    r = subprocess.run(args, input=inp, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f'{method} {path} failed: {r.stdout.strip()}')
    return json.loads(r.stdout)


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def local_files() -> list[pathlib.Path]:
    out = []
    for name in sorted(ROOT_FILES):
        p = LOCAL / name
        if p.exists():
            out.append(p)
    for d in sorted(DIRS):
        out.extend(sorted((LOCAL / d).rglob('*')))
    return [p for p in out if p.is_file() and '__pycache__' not in p.parts]


def refresh_sitemap_mirror() -> None:
    """Mirror dist sitemap into docs/ for GitHub Pages (Google cannot
    fetch the Tencent server). Page URLs stay wangshi.ldtiger.com;
    only the index's child loc points at the Pages copy."""
    dist = LOCAL / 'dist'
    child = dist / 'sitemap-0.xml'
    index = dist / 'sitemap-index.xml'
    if not (child.exists() and index.exists()):
        return
    docs = LOCAL / 'docs'
    docs.mkdir(exist_ok=True)
    (docs / 'sitemap-0.xml').write_bytes(child.read_bytes())
    (docs / 'sitemap-index.xml').write_text(
        index.read_text().replace(
            'https://wangshi.ldtiger.com/sitemap-0.xml',
            'https://ldtech007.github.io/wangshi/sitemap-0.xml'))
    (docs / '.nojekyll').touch()


def main() -> int:
    refresh_sitemap_mirror()
    try:
        tree = gh('GET', f'/repos/{REPO}/git/trees/{BRANCH}?recursive=1')
        remote = {t['path']: t['sha'] for t in tree.get('tree', [])}
    except RuntimeError:
        remote = {}  # empty repo: no main branch yet
    changed = []
    for p in local_files():
        rel = p.relative_to(LOCAL).as_posix()
        data = p.read_bytes()
        if remote.get(rel) == blob_sha(data):
            continue
        body = {
            'message': f'Add {rel}' if rel not in remote else f'Update {rel}',
            'content': base64.b64encode(data).decode(),
            'branch': BRANCH,
        }
        if rel in remote:
            body['sha'] = remote[rel]
        gh('PUT', f'/repos/{REPO}/contents/{rel}', body)
        changed.append(rel)
        print(f'pushed {rel}')
    print(f'done: {len(changed)} file(s) pushed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
