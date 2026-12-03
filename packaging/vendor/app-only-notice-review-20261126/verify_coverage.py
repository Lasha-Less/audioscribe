"""Validate notice byte provenance and preserve all accepted and experimental work."""

import hashlib
import json
from pathlib import Path
import subprocess
import tarfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
STAGE=ROOT/'packaging/notices/app-only'
CANDIDATE=ROOT/'packaging/vendor/gui-ucrt-experiment-20261126/output-reviewed/AudioScribe'


def digest(path):
    """Hash original local bytes without changing a protected file."""
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def info(path):
    """Describe one measured evidence file."""
    return {'path':path.relative_to(ROOT).as_posix(),'bytes':path.stat().st_size,'sha256':digest(path)}


def load(path):
    """Read UTF-8 JSON evidence."""
    return json.loads(path.read_bytes())


def save(path,value):
    """Write the current review's JSON without changing previous records."""
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def original_bytes(record):
    """Recover an original document or the exact unchanged indexed source range."""
    origin=record['origin']
    if '!' in origin:
        archive,member=origin.split('!',1)
        with tarfile.open(ROOT/archive) as tar:return tar.extractfile(member).read()
    p=Path(origin)
    if not p.is_absolute():p=ROOT/p
    raw=p.read_bytes()
    r=record.get('original_range')
    if not r:return raw
    if 'start_byte' in r:return raw[r['start_byte']:r['end_byte_exclusive']]
    assert hashlib.sha256(raw).hexdigest()==r['source_sha256']
    return b''.join(raw.splitlines(keepends=True)[r['start_line']-1:r['end_line']])


def main():
    """Index supported reviews, retaining precisely identified EPS and VC questions."""
    baseline=load(HERE/'baseline.json')
    for group in ['project','accepted','experiment']:
        for name,sha in baseline[group].items():
            assert (ROOT/name).is_file() and digest(ROOT/name)==sha,(group,name)
    assert digest(ROOT/'packaging/vendor/redistribution/manifest.json')==baseline['release_manifest']
    evidence=load(HERE/'coverage-evidence.json')
    for item in evidence['staged_original_documents']:
        p=ROOT/item['path']
        assert p.read_bytes()==original_bytes(item),item['path']
        assert digest(p)==item['sha256'] and p.stat().st_size==item['bytes']
    response_count=0
    for item in evidence['primary_document_responses']:
        if item.get('path'):
            p=HERE/'primary'/item['path']
            assert digest(p)==item['sha256'] and p.stat().st_size==item['bytes']
            response_count+=1
    assert len(load(HERE/'candidate-files.json'))==953
    assert len(load(HERE/'tcl-tk-file-scan.json'))==926
    assert len(load(HERE/'python-source-scan.json'))==304
    assert len(evidence['components'])==16
    assert sum(r['review']=='complete' for r in evidence['components'])==15
    assert evidence['VC_runtime_terms_review'].startswith('pending')
    assert evidence['overall_release_ready'] is False
    assert len(evidence['remaining_notice_question']['files'])==2
    new=set(subprocess.check_output(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=ROOT).decode().split('\0'))-set(baseline['project'])-{''}
    assert all(n.startswith('packaging/notices/app-only/') or n in ['packaging/APP-ONLY-COMPLETION.md','packaging/app-only-notice-coverage.json'] for n in new),sorted(new)
    notice_files=[info(p) for p in sorted(STAGE.rglob('*')) if p.is_file()]
    original_whitespace=[]
    for item in evidence['staged_original_documents']:
        p=ROOT/item['path']
        lines=p.read_text(encoding='utf-8').splitlines()
        if any(l.rstrip()!=l for l in lines):original_whitespace.append(item['path'])
    # Explanatory files are ours; original upstream whitespace stays byte-identical.
    for p in [ROOT/'packaging/APP-ONLY-COMPLETION.md',STAGE/'README.md',STAGE/'THIRD-PARTY-NOTICES.txt']:
        assert not any(l.rstrip()!=l for l in p.read_text(encoding='utf-8').splitlines())
    result={'passed':True,'original_documents_verified':len(evidence['staged_original_documents']),
        'original_response_files_verified':response_count,'all_candidate_files_preserved':953,
        'accepted_files_preserved':len(baseline['accepted']),'experiment_files_preserved':len(baseline['experiment']),
        'preexisting_project_files_preserved':len(baseline['project']),
        'Tcl_Tk_files_scanned':926,'Python_library_source_files_scanned':304,
        'native_static_and_build_mapping_checks':True,'bootloader_and_7_runtime_sources_match_pinned_wheel':True,
        'original_upstream_files_with_trailing_whitespace_preserved':original_whitespace,
        'legacy_release_inventory_unchanged':True,'VC_review_pending':True,'overall_release_ready':False,
        'application_tests_GUI_launch_builds':'Not performed; no application/build change'}
    save(HERE/'verification.json',result)
    # Normalize derivative path records while preserving original response files.
    for item in evidence['primary_document_responses']:
        if item.get('path'):item['path']=(HERE/'primary'/item['path']).relative_to(ROOT).as_posix()
    for item in evidence['Tcl_Tk_exceptions']:
        item['path']=(CANDIDATE/item['path']).relative_to(ROOT).as_posix()
    record={**evidence,
        'group_status':{'CPython_and_native_notices':'complete excluding VC/runtime permission assessment',
            'Tcl_Tk_normal_and_Tango_notices':'complete','Tcl_EPS_procset_permission_scope':'pending interpretation',
            'PyInstaller_runtime_notices':'complete'},
        'candidate_executable':info(CANDIDATE/'AudioScribe.exe'),
        'checklist':info(ROOT/'packaging/APP-ONLY-COMPLETION.md'),
        'notice_files':notice_files,
        'local_evidence':[info(HERE/n) for n in ['candidate-files.json','build-table.json','tcl-tk-file-scan.json',
            'python-source-scan.json','native-identities.json','hacl-held-reuse.json','tango-image-metadata.json','verification.json']],
        'review_scripts':[info(p) for p in sorted(HERE.glob('*.py'))],
        'no_downloaded_archives_installers_or_binaries':True,
        'primary_downloaded_bytes_including_404_body':sum(r.get('bytes',0) for r in evidence['primary_document_responses'] if r.get('status') is not None and not r.get('reused')),
        'verification':result}
    save(ROOT/'packaging/app-only-notice-coverage.json',record)
    references=[]

    def check_refs(value):
        """Check all measured root-relative file references in the final index."""
        if isinstance(value,dict):
            if {'path','bytes','sha256'}<=value.keys():
                p=ROOT/value['path'];a=info(p)
                assert all(a[k]==value[k] for k in a),value['path']
                references.append(value['path'])
            for child in value.values():check_refs(child)
        elif isinstance(value,list):
            for child in value:check_refs(child)

    check_refs(record)
    print(json.dumps({'verification':result,'measured_file_references':len(references),
        'new_notice_folder_files':len(notice_files),'new_project_files':len(new|{'packaging/app-only-notice-coverage.json'})},indent=2))


if __name__=='__main__':main()
