"""Retrieve only identified primary notice and version-mapping documents."""

from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import urllib.error
import urllib.request

HERE=Path(__file__).resolve().parent
DOCUMENTS=[
 ('cpython-get-externals.bat','https://raw.githubusercontent.com/python/cpython/v3.14.5/PCbuild/get_externals.bat'),
 ('cpython-pcbuild-index.json','https://api.github.com/repos/python/cpython/contents/PCbuild?ref=v3.14.5'),
 ('tcl-zlib.h','https://raw.githubusercontent.com/tcltk/tcl/core-8-6-15/compat/zlib/zlib.h'),
 ('tcl-makefile.vc','https://raw.githubusercontent.com/tcltk/tcl/core-8-6-15/win/makefile.vc'),
 ('zlib-ng-LICENSE.md','https://raw.githubusercontent.com/zlib-ng/zlib-ng/2.2.4/LICENSE.md'),
 ('cc-by-sa-3.0-legalcode.txt','https://creativecommons.org/licenses/by-sa/3.0/legalcode.txt'),
 ('tk-images-README','https://raw.githubusercontent.com/tcltk/tk/core-8-6-15/library/images/README'),
 ('openssl-root-index.json','https://api.github.com/repos/openssl/openssl/contents?ref=openssl-3.0.20'),
 ('openssl-LICENSE.txt','https://raw.githubusercontent.com/openssl/openssl/openssl-3.0.20/LICENSE.txt'),
]


def retrieve(item):
    """Preserve original response bytes and origin/hash; never execute downloaded text."""
    name,url=item
    target=HERE/'primary'/name;target.parent.mkdir(exist_ok=True)
    if target.exists():
        return {'path':target.name,'origin':url,'status':200,'reused':True,
                'bytes':target.stat().st_size,'sha256':hashlib.sha256(target.read_bytes()).hexdigest()}
    request=urllib.request.Request(url,headers={'User-Agent':'AudioScribe-app-notice-review','Accept':'application/vnd.github+json' if 'api.github' in url else '*/*'})
    try:
        with urllib.request.urlopen(request,timeout=25) as response:
            data=response.read(1_000_001);status=response.status;resolved=response.url
        assert len(data)<=1_000_000,'Unexpected document size'
        target.write_bytes(data)
        return {'path':target.name,'origin':url,'resolved':resolved,'status':status,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
    except urllib.error.HTTPError as error:
        data=error.read(20000)
        (HERE/'primary'/(name+'.http-error')).write_bytes(data)
        return {'path':name+'.http-error','origin':url,'status':error.code,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
    except urllib.error.URLError as error:
        return {'path':None,'origin':url,'status':None,'error':str(error)}


def main():
    """Bound this pass to the declared small files, recording failed sources too."""
    with ThreadPoolExecutor(max_workers=5) as executor:results=list(executor.map(retrieve,DOCUMENTS))
    with (HERE/'document-responses.jsonl').open('a',encoding='utf-8') as stream:
        for r in results:stream.write(json.dumps(r)+'\n')
    print(json.dumps(results,indent=2))
    if any(r['status'] is None for r in results):raise SystemExit(2)


if __name__=='__main__':main()
