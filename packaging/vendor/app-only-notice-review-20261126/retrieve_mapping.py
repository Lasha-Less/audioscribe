"""Retrieve the finite follow-up documents identified by actual component evidence."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from retrieve_documents import retrieve

HERE=Path(__file__).resolve().parent
DOCUMENTS=[
 ('cpython-zlib-ng.vcxproj','https://raw.githubusercontent.com/python/cpython/v3.14.5/PCbuild/zlib-ng.vcxproj'),
 ('tcl-zlib-win64-index.json','https://api.github.com/repos/tcltk/tcl/contents/compat/zlib/win64?ref=core-8-6-15'),
 ('cpython-license.rst','https://raw.githubusercontent.com/python/cpython/v3.14.5/Doc/license.rst'),
 ('cpython-config.c','https://raw.githubusercontent.com/python/cpython/v3.14.5/PC/config.c'),
 ('cpython-pythoncore.vcxproj','https://raw.githubusercontent.com/python/cpython/v3.14.5/PCbuild/pythoncore.vcxproj'),
 ('cpython-hacl-index.json','https://api.github.com/repos/python/cpython/contents/Modules/_hacl?ref=v3.14.5'),
 ('tcl-libtommath-LICENSE','https://raw.githubusercontent.com/tcltk/tcl/core-8-6-15/libtommath/LICENSE'),
]


def main():
    """Record only these identified primary files; no binaries or archives."""
    with ThreadPoolExecutor(max_workers=5) as executor:results=list(executor.map(retrieve,DOCUMENTS))
    with (HERE/'document-responses.jsonl').open('a',encoding='utf-8') as stream:
        for r in results:stream.write(json.dumps(r)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':main()
