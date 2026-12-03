"""Prepare original app-only notice texts and a scoped coverage map, without release assembly."""

import ast
import hashlib
import json
from pathlib import Path
import re
import tarfile
import zlib

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
STAGE=ROOT/'packaging/notices/app-only'
CANDIDATE=ROOT/'packaging/vendor/gui-ucrt-experiment-20261126/output-reviewed/AudioScribe'
RECORDS=[]


def info(path):
    """Record measured original bytes using a project-relative path."""
    raw=path.read_bytes()
    return {'path':path.relative_to(ROOT).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}


def put(name,raw,origin,subset=None):
    """Copy unchanged original document bytes or an explicitly indexed original range."""
    target=STAGE/name;target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():assert target.read_bytes()==raw,name
    else:target.write_bytes(raw)
    record={**info(target),'origin':origin,'original_text_unchanged':True}
    if subset:record['original_range']=subset
    RECORDS.append(record)
    return record


def local(name,path):
    """Reuse a held file without modifying the original."""
    return put(name,path.read_bytes(),str(path.relative_to(ROOT)))


def member(name,archive,suffix):
    """Reuse the exact permission member from an already held original archive."""
    with tarfile.open(archive) as tar:
        source=next(m for m in tar.getmembers() if m.isfile() and m.name.endswith(suffix))
        raw=tar.extractfile(source).read()
    return put(name,raw,str(archive.relative_to(ROOT))+'!'+source.name)


def source_lines(name,path,start,end):
    """Preserve inclusive one-based source lines without rewriting original notice text."""
    raw=b''.join(path.read_bytes().splitlines(keepends=True)[start-1:end])
    return put(name,raw,str(path),{'start_line':start,'end_line':end,'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest()})


def main():
    """Stage finite notice coverage while retaining the EPS interpretation and VC gaps."""
    STAGE.mkdir(parents=True,exist_ok=True)
    primary=HERE/'primary';held=ROOT/'packaging/vendor/redistribution'
    python=local('python/LICENSE-installed.txt',held/'python/LICENSE.txt')
    supplement=local('python/INCORPORATED-SOFTWARE-3.14.5.rst',primary/'cpython-license.rst')
    for label,path in [('OpenSSL-3.0.20-LICENSE.txt','openssl-LICENSE.txt'),('zlib-ng-2.2.4-LICENSE.md','zlib-ng-LICENSE.md'),
                       ('HACL-project-APACHE.txt','hacl-project-LICENSE')]:local('python/'+label,primary/path)
    member('python/libffi-3.4.4-LICENSE.txt',held/'audit-20261120/yt-dlp-sources/cpython-libffi-3.4.4.tar.gz','/LICENSE')
    member('python/XZ-5.2.5-COPYING.txt',held/'audit-20261120/yt-dlp-sources/cpython-xz-5.2.5.tar.gz','/COPYING')
    local('python/mpdecimal-4.0.0-COPYRIGHT.txt',held/'yt-mpdecimal-source-20261125/documents/mpdecimal-4.0.0/COPYRIGHT.txt')
    raw=(HERE/'held-exact-hacl/Hacl_Hash_MD5.c').read_bytes();end=raw.index(b'*/')+2
    put('python/HACL-generated-MIT-header.txt',raw[:end],str((HERE/'held-exact-hacl/Hacl_Hash_MD5.c').relative_to(ROOT)),{'start_byte':0,'end_byte_exclusive':end})
    raw=(primary/'cpython-krml-target.h').read_bytes();end=raw.index(b'*/')+2
    put('python/KaRaMeL-header.txt',raw[:end],str((primary/'cpython-krml-target.h').relative_to(ROOT)),{'start_byte':0,'end_byte_exclusive':end})
    source_lines('python/zlib-1.3.1-header.txt',primary/'tcl-zlib.h',1,25)
    lib=Path('C:/Program Files/Python314/Lib')
    for name,relative,start,end in [('tarfile','tarfile.py',1,27),('logging','logging/__init__.py',1,15),
        ('simpledialog','tkinter/simpledialog.py',1,10),('Secret-Labs-SRE','re/__init__.py',1,15)]:
        source_lines('python/stdlib/'+name+'-notice.txt',lib/relative,start,end)
    tree=ast.parse((lib/'platform.py').read_text(encoding='utf-8'))
    assignment=next(n for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='__copyright__' for t in n.targets))
    source_lines('python/stdlib/platform-notice.txt',lib/'platform.py',assignment.lineno,assignment.end_lineno)
    local('tcl-tk/TCL-TK-8.6.15-NOTICES.txt',held/'python/TCL-TK-LICENSES.txt')
    local('tcl-tk/LibTomMath-LICENSE.txt',primary/'tcl-libtommath-LICENSE')
    local('tcl-tk/Tango-CC-BY-SA-3.0.txt',primary/'cc-by-sa-3.0-legalcode.txt')
    source_lines('tcl-tk/Tango-original-header.txt',CANDIDATE/'_internal/_tk_data/icons.tcl',1,12)
    local('tcl-tk/Tcl-logo-upstream-README.txt',primary/'tk-images-README')
    local('pyinstaller/COPYING-6.22.3.txt',ROOT/'packaging/notices/upstream/PyInstaller-COPYING.txt')
    pyinstaller=ROOT/'.venv-build/Lib/site-packages/PyInstaller'
    modules=[]
    for name in ['pyiboot01_bootstrap','pyimod01_archive','pyimod02_importers','pyimod03_ctypes','pyimod04_pywin32']:
        path=pyinstaller/'loader'/(name+'.py')
        source_lines('pyinstaller/'+name+'-header.txt',path,1,10)
        modules.append({'module':name,'source':info(path),'terms':'GPL-2.0-or-later WITH bootloader exception'})
    for name in ['pyi_rth_inspect','pyi_rth__tkinter']:
        path=pyinstaller/'hooks/rthooks'/(name+'.py')
        source_lines('pyinstaller/'+name+'-header.txt',path,1,10)
        modules.append({'module':name,'source':info(path),'terms':'Apache-2.0'})
    local('fonts/Inter-OFL.txt',ROOT/'packaging/notices/upstream/Inter-OFL.txt')
    candidate_python=(CANDIDATE/'_internal/python314.dll').read_bytes()
    assert candidate_python==Path('C:/Program Files/Python314/python314.dll').read_bytes()
    assert zlib.ZLIBNG_VERSION=='2.2.4'
    native=json.loads((HERE/'native-identities.json').read_bytes())
    assert native['zlib_DLL']['returned_literal']=='1.3.1'
    assert 'ZLIB_COMPAT' in (primary/'cpython-zlib-ng.vcxproj').read_text()
    assert '<ConfigurationType>StaticLibrary</ConfigurationType>' in (primary/'cpython-zlib-ng.vcxproj').read_text()
    scan=json.loads((HERE/'tcl-tk-file-scan.json').read_bytes())
    eps=[r for r in scan if r['path'].endswith('.eps')]
    assert len(eps)==2
    exceptions=[]
    for r in scan:
        if r['path'].endswith('icons.tcl'):exceptions.append({**r,'review':'complete with attribution/licence preservation','terms':'CC-BY-SA-3.0 for Tango icons; original script copyright retained'})
        elif r['path'].endswith('.eps'):exceptions.append({**r,'review':'pending interpretation, not an established missing file','question':'Does the general Tk licence and upstream logo-use permission adequately cover the Adobe Illustrator procsets embedded in this EPS? No direct Adobe grant is asserted.'})
    component_rows=[
        ('CPython core/stdlib','3.14.5','python314.dll, base_library.zip and stdlib PYZ entries',
         'PSF and included historical licences; original per-module exceptions retained',
         ['python/LICENSE-installed.txt','python/INCORPORATED-SOFTWARE-3.14.5.rst','python/stdlib/'], 'complete'),
        ('HACL generated hashing / HMAC','CPython 3.14.5 vendored revision 8ba599b2f6c9701b3dc961db895b0856a2210f76','python314.dll built-in hashes/HMAC',
         'MIT generated implementations; Apache project/support code; original KaRaMeL notices retained',
         ['python/HACL-generated-MIT-header.txt','python/HACL-project-APACHE.txt','python/KaRaMeL-header.txt'],'complete'),
        ('Mersenne Twister, SipHash, dtoa, mimalloc and other incorporated core code','CPython 3.14.5 snapshot','python314.dll',
         'Version-matched CPython legal supplement retains original BSD/MIT/permissive notices; broad coverage is intentional',
         ['python/INCORPORATED-SOFTWARE-3.14.5.rst'],'complete'),
        ('OpenSSL','3.0.20','libcrypto-3.dll, libssl-3.dll, _ssl.pyd, _hashlib.pyd',
         'Apache-2.0; exact release root declares LICENSE.txt and no separate root NOTICE file',
         ['python/OpenSSL-3.0.20-LICENSE.txt'],'complete'),
        ('bzip2','1.0.8 (Python recipe)','_bz2.pyd','Original Julian Seward notice retained in installed Python aggregate',['python/LICENSE-installed.txt'],'complete'),
        ('libffi','3.4.4 (Python recipe)','libffi-8.dll and _ctypes.pyd','MIT; original Anthony Green/Red Hat copyright and permission text',['python/libffi-3.4.4-LICENSE.txt','python/LICENSE-installed.txt'],'complete'),
        ('libmpdec','4.0.0 (frozen runtime and recipe)','_decimal.pyd','BSD-2-Clause; exact 4.0.0 copyright supplements older generic documentation',['python/mpdecimal-4.0.0-COPYRIGHT.txt'],'complete'),
        ('liblzma','5.2.5 (Python recipe)','_lzma.pyd','Public domain and explicit fallback grant in COPYING; GPL helper scripts are not shipped; Microsoft compiler runtime remains separate',['python/XZ-5.2.5-COPYING.txt'],'complete'),
        ('Zstandard / CPython bindings','1.5.7 / CPython 3.14.5','_zstd.pyd and compression.zstd','Meta BSD notice plus Ma Lin/contributors BSD binding notice',['python/LICENSE-installed.txt','python/INCORPORATED-SOFTWARE-3.14.5.rst'],'complete'),
        ('Python zlib-ng','2.2.4','Statically linked inside python314.dll; zlib is builtin','zlib licence; acknowledgement optional for binary products',['python/zlib-ng-2.2.4-LICENSE.md'],'complete'),
        ('Tcl classic zlib','1.3.1','Separate zlib1.dll','zlib licence; statically decoded zlibVersion literal, versioned Tcl makefile/header and DLL identity distinguish it from builtin zlib-ng',['python/zlib-1.3.1-header.txt'],'complete'),
        ('Tcl/Tk normal scripts and resources','8.6.15','926 scanned resource/script files, except separately mapped items','Tcl/Tk licence, original file-level copyrights retained; LibTomMath public domain notice supplied',['tcl-tk/TCL-TK-8.6.15-NOTICES.txt','tcl-tk/LibTomMath-LICENSE.txt'],'complete'),
        ('Tango icons','Tk 8.6.15 icons.tcl snapshot','_tk_data/icons.tcl','CC-BY-SA-3.0; retain supplied attribution, original licence link and bytes; no restrictions/DRM on these icons; collection does not become CC-BY-SA as a whole',['tcl-tk/Tango-CC-BY-SA-3.0.txt','tcl-tk/Tango-original-header.txt'],'complete'),
        ('Tcl EPS logos / embedded Adobe procsets','Tk 8.6.15 snapshot','_tk_data/images/logo.eps and pwrdLogo.eps','Logo-use README exists; direct embedded-procset scope remains an interpretation question',['tcl-tk/Tcl-logo-upstream-README.txt','tcl-tk/TCL-TK-8.6.15-NOTICES.txt'],'pending interpretation'),
        ('PyInstaller bootloader/loaders','6.22.3','windowed executable code and five loader members','Bootloader exception; copied source headers/credits and full COPYING; executable .text matches pinned installed wheel bootloader',['pyinstaller/COPYING-6.22.3.txt','pyinstaller/'],'complete'),
        ('PyInstaller runtime hooks','6.22.3','pyi_rth_inspect, pyi_rth__tkinter','Apache-2.0; original copyright headers/full licence retained; no _pyi_rth_utils/isolated/fake-module member found',['pyinstaller/COPYING-6.22.3.txt','pyinstaller/'],'complete'),
    ]
    components=[dict(zip(['component','version','shipped_location','terms_and_conditions','notice_paths','review'],row)) for row in component_rows]
    response_records=[json.loads(l) for l in (HERE/'document-responses.jsonl').read_text().splitlines()]
    downloaded=sum(r.get('bytes',0) for r in response_records if r.get('status')==200 and not r.get('reused'))
    # The index is evidence only: no old inventory role is advanced.
    evidence={'date':'2026-11-26','scope':'App-only notice coverage for the preserved successful experimental GUI',
        'overall_release_ready':False,'VC_runtime_terms_review':'pending and excluded from these completion claims',
        'components':components,'staged_original_documents':RECORDS,
        'PyInstaller_module_mapping':modules,'Tcl_Tk_exceptions':exceptions,
        'zlib_identity':{'resolved_distinction':True,'candidate_python_DLL_equal_installed':True,
            'builtin_ZLIBNG_VERSION':zlib.ZLIBNG_VERSION,'builtin_ZLIB_VERSION':zlib.ZLIB_VERSION,
            'builtin_ZLIB_RUNTIME_VERSION':zlib.ZLIB_RUNTIME_VERSION,
            'separate_DLL_version':native['zlib_DLL']['returned_literal'],
            'positive_evidence':['frozen builtin runtime .zlib-ng strings','same Python DLL current introspection reports ZLIBNG_VERSION 2.2.4',
                'CPython versioned recipe pin and static ZLIB_COMPAT project','statically decoded separate DLL export and Tcl x64 copy rule/header'],
            'upstream_Tcl_binary_Git_blob_match':False,
            'limitation':'Local DLL Git blob differs from Tcl repository prebuilt; exact rebuild/signing history is not established and no binary was downloaded. This does not prevent notice coverage for its declared zlib 1.3.1 identity.'},
        'primary_document_responses':response_records,'downloaded_document_metadata_bytes':downloaded,
        'OpenSSL_NOTICE_check':'Exact release root index has LICENSE.txt and no separate NOTICE filename; no synthetic NOTICE is invented',
        'HACL_NOTICE_check':'Pinned project root has LICENSE and no separate NOTICE filename; support/project Apache text retained alongside generated MIT header',
        'mimalloc_document_attempt':'Objects/mimalloc/LICENSE returned 404; version-matched CPython Doc/license.rst supplies its original MIT notice, so this is not an open collection blocker',
        'required_vs_preference':{
            'required':'Retain applicable copyright/permission/disclaimer texts and Apache/CC conditions; scope recipient terms correctly; Microsoft VC conditions remain separate.',
            'project_preference':'Hashes, static source mapping, broader canonical notice collection and optional zlib/liblzma acknowledgements.',
            'not_required_by_reviewed_terms':'Full compiler sources, byte-identical rebuild or exact minimal source subset merely to distribute these permissive-library binaries.'},
        'remaining_notice_question':{'id':'A-NOTICE-EPS','files':[r['path'] for r in eps],
            'type':'Unresolved permission-scope interpretation, not a demonstrated missing original notice',
            'evidence':'General Tk grant and specific logo-use README support reuse, but neither expressly names the Adobe Illustrator procset code; no conflicting redistribution clause found in the files.',
            'next_step':'Review that narrow interpretation, or approve exclusion of these two unused EPS resources from a future app-only build; no current build changed. No shipped Tcl script references either EPS filename.'},
        'preservation':'Existing accepted/experimental builds and external-tool evidence untouched; legacy inventory flags unchanged',
        'checks':'Static reads, hashes, exact policy/source mappings and notice scans; no GUI launch or tests/builds performed',
        'staging_directory':STAGE.relative_to(ROOT).as_posix()}
    (HERE/'coverage-evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'components':len(components),'reviews_complete':sum(r['review']=='complete' for r in components),
        'pending':['A-NOTICE-EPS','VC terms separate'],'original_notices_staged':len(RECORDS),
        'downloaded_document_metadata_bytes':downloaded},indent=2))


if __name__=='__main__':main()
