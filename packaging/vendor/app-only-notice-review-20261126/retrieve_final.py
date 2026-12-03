"""Obtain the final identified HACL permission record and no unrelated packages."""

import json
from pathlib import Path
from retrieve_documents import retrieve

HERE=Path(__file__).resolve().parent


def main():
    """Preserve the exact CPython-vendored HACL README and public licence header."""
    items=[('cpython-hacl-README.md','https://raw.githubusercontent.com/python/cpython/v3.14.5/Modules/_hacl/README.md'),
           ('cpython-hacl-MD5.c','https://raw.githubusercontent.com/python/cpython/v3.14.5/Modules/_hacl/Hacl_Hash_MD5.c')]
    results=[retrieve(item) for item in items]
    with (HERE/'document-responses.jsonl').open('a',encoding='utf-8') as stream:
        for r in results:stream.write(json.dumps(r)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':main()
