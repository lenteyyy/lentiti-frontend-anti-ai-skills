"""Install the skill collection and pinned upstream source snapshots."""

import argparse
import concurrent.futures
import hashlib
import json
import os
import shutil
import tarfile
import tempfile
import time
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / 'repositories.lock.json').read_text(encoding='utf-8'))


def source_is_ready(destination, record):
    receipt = destination / '.lentiti-source.json'
    if not receipt.is_file():
        return False
    return json.loads(receipt.read_text()).get('revision') == record['revision']


def fetch_source(record, cache):
    destination = cache / record['id']
    if source_is_ready(destination, record):
        return destination
    if destination.exists():
        raise RuntimeError('Existing source has a different version: ' + str(destination))
    url = 'https://codeload.github.com/' + record['repository'] + '/tar.gz/' + record['revision']
    cache.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.download-', dir=cache) as temp:
        staging = Path(temp)
        archive = staging / 'source.tar.gz'
        for attempt in range(3):
            try:
                request = urllib.request.Request(url, headers={'User-Agent': 'lentiti-frontend-skills/1.0'})
                with urllib.request.urlopen(request, timeout=120) as response, archive.open('wb') as output:
                    shutil.copyfileobj(response, output)
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
        extracted = staging / 'source'
        extracted.mkdir()
        files = 0
        with tarfile.open(archive, 'r:gz') as package:
            for member in package:
                relative = PurePosixPath(member.name)
                if relative.is_absolute() or '..' in relative.parts:
                    raise ValueError('Unsafe archive path')
                parts = relative.parts[1:]
                if not parts or not member.isfile():
                    continue
                target = extracted.joinpath(*parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                stream = package.extractfile(member)
                if stream is None:
                    raise ValueError('Unreadable archive member')
                with stream, target.open('wb') as output:
                    shutil.copyfileobj(stream, output)
                files += 1
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if record.get('archive_sha256') and digest != record['archive_sha256']:
            raise RuntimeError('Source archive checksum mismatch: ' + record['repository'])
        receipt = {'repository': record['repository'], 'revision': record['revision'],
                   'archive_sha256': digest, 'files': files, 'skipped_nonregular': True}
        (extracted / '.lentiti-source.json').write_text(json.dumps(receipt, indent=2) + '\n')
        os.replace(extracted, destination)
    print('Source ready ' + record['repository'], flush=True)
    return destination


def managed_files(folder):
    return {str(path.relative_to(folder)): path.read_bytes()
            for path in folder.rglob('*') if path.is_file()
            and 'assets' not in path.relative_to(folder).parts
            and path.name != '.lentiti-install.json'}


def preflight_install(source_folders, destinations):
    for destination in destinations:
        for source in source_folders:
            target = destination / source.name
            if target.is_symlink():
                raise RuntimeError('Existing skill is a symlink: ' + str(target))
            if target.exists() and managed_files(target) != managed_files(source):
                raise RuntimeError('Existing skill contains other edits: ' + str(target))


def install_skill(source, root, cache, records):
    target = root / source.name
    source_id = source.name.removeprefix('lentiti-')
    upstream = cache if source.name == 'lentiti-frontend-anti-ai' else cache / source_id
    link_name = 'source-cache' if source.name == 'lentiti-frontend-anti-ai' else 'source'
    if target.exists():
        link = target / 'assets' / link_name
        if not link.is_symlink() or link.resolve() != upstream.resolve():
            raise RuntimeError('Existing skill has an unexpected source link: ' + str(target))
        return
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.lentiti-', dir=root) as temporary:
        staging = Path(temporary) / source.name
        shutil.copytree(source, staging)
        (staging / 'assets').mkdir(exist_ok=True)
        (staging / 'assets' / link_name).symlink_to(upstream, target_is_directory=True)
        receipt = {'bundle': 'lentiti-frontend-anti-ai-skills', 'skill': source.name,
                   'source_cache': str(cache.resolve()), 'repositories': len(records)}
        (staging / '.lentiti-install.json').write_text(json.dumps(receipt, indent=2) + '\n')
        os.replace(staging, target)
    print('Skill installed ' + str(target), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--target', choices=('both', 'codex', 'antigravity'), default='both')
    parser.add_argument('--codex-root', type=Path, default=Path.home() / '.codex/skills')
    parser.add_argument('--antigravity-root', type=Path, default=Path.home() / '.gemini/config/skills')
    parser.add_argument('--cache', type=Path, default=ROOT / 'source-cache')
    parser.add_argument('--fetch-only', action='store_true')
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error('--workers must be positive')
    cache = args.cache.expanduser().resolve()
    records = MANIFEST['repositories']
    folders = sorted((ROOT / 'skills').iterdir())
    destinations = []
    if args.target in ('both', 'codex'):
        destinations.append(args.codex_root.expanduser().resolve())
    if args.target in ('both', 'antigravity'):
        destinations.append(args.antigravity_root.expanduser().resolve())
    if not args.fetch_only:
        preflight_install(folders, destinations)
    if args.offline:
        missing = [record['id'] for record in records
                   if not source_is_ready(cache / record['id'], record)]
        if missing:
            raise RuntimeError('Missing pinned sources: ' + ', '.join(missing))
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            list(pool.map(lambda record: fetch_source(record, cache), records))
    if not args.fetch_only:
        for destination in destinations:
            for folder in folders:
                install_skill(folder, destination, cache, records)
    print(json.dumps({'sources': len(records), 'skills_per_target': len(folders),
                      'targets': [str(path) for path in destinations],
                      'fetch_only': args.fetch_only}, ensure_ascii=False))


if __name__ == '__main__':
    main()
