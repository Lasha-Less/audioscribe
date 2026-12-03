"""Regenerate or check the pinned OpenSSL preparation project without building."""

import argparse
import hashlib
import json
from pathlib import Path

ORIGINAL_SHA256 = '169b7d2129e26dbbffe5b9b3cc05885e6ba9e78d9d85d5fce0de17001e7e9153'
OLD_ITEM = b'<_Built Include="$(opensslDir)\\LICENSE" />'
NEW_ITEM = b'<_Built Include="$(opensslDir)\\LICENSE.txt" />'


def reconstruct(original):
    """Reject any other baseline and make only the licence-copy correction."""
    if hashlib.sha256(original).hexdigest() != ORIGINAL_SHA256:
        raise ValueError('Original project does not match the pinned historical file.')
    if original.count(OLD_ITEM) != 1:
        raise ValueError('Expected exactly one original licence-copy item.')
    return original.replace(OLD_ITEM, NEW_ITEM, 1)


def check_files(directory):
    """Verify all declared local artifacts and reproduce the corrected bytes."""
    manifest = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
    for record in manifest['files']:
        path = directory / record['path']
        data = path.read_bytes()
        if len(data) != record['bytes'] or hashlib.sha256(data).hexdigest() != record['sha256']:
            raise ValueError('Artifact integrity check failed: ' + record['path'])
    actual = reconstruct((directory / 'original/openssl.vcxproj').read_bytes())
    if actual != (directory / 'reconstructed/openssl.vcxproj').read_bytes():
        raise ValueError('Reconstructed project has changes beyond the licence-copy correction.')
    return actual


def main():
    """Check by default; optionally write a new project without overwriting files."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check the pinned artifacts; this is the default.')
    parser.add_argument('--output', type=Path, help='Write the corrected project to a new file; never overwrite.')
    args = parser.parse_args()
    result = check_files(Path(__file__).resolve().parent)
    if args.output:
        with args.output.open('xb') as output:
            output.write(result)
        print('Wrote corrected project:', args.output)
    print('Verified the pinned original and the single licence-copy correction. No build executed.')


if __name__ == '__main__':
    main()
