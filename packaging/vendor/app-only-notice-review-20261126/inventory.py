"""Inventory the preserved GUI candidate and scan local notice-bearing source files."""

import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
EXPERIMENT=ROOT/'packaging/vendor/gui-ucrt-experiment-20261126'
CANDIDATE=EXPERIMENT/'output-reviewed/AudioScribe'


def digest(path):
    """Hash original file bytes without printing their contents."""
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def save(name,value):
    """Store the bounded review's static evidence as UTF-8 JSON."""
    (HERE/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    """Preserve baseline identities and enumerate actual candidate components."""
    names=subprocess.check_output(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=ROOT).decode().split('\0')
    baseline={'project':{n:digest(ROOT/n) for n in names if n and (ROOT/n).is_file()},
        'accepted':{p.relative_to(ROOT).as_posix():digest(p) for p in (ROOT/'dist/AudioScribe').rglob('*') if p.is_file()},
        'experiment':{p.relative_to(ROOT).as_posix():digest(p) for p in EXPERIMENT.rglob('*') if p.is_file()},
        'release_manifest':digest(ROOT/'packaging/vendor/redistribution/manifest.json')}
    if (HERE/'baseline.json').exists():
        assert json.loads((HERE/'baseline.json').read_bytes())==baseline,'Preserve original baseline'
    else:
        save('baseline.json',baseline)
    files=[{'path':p.relative_to(CANDIDATE).as_posix(),'bytes':p.stat().st_size,'sha256':digest(p)}
        for p in sorted(CANDIDATE.rglob('*')) if p.is_file()]
    save('candidate-files.json',files)
    toc=next((EXPERIMENT/'build-reviewed').rglob('Analysis-00.toc'))
    rows=[]

    def walk(value):
        """Read PyInstaller's literal TOC without executing a spec or build script."""
        if isinstance(value,(list,tuple)):
            if len(value)==3 and isinstance(value[0],str) and isinstance(value[1],str) and value[2] in ('PYMODULE','PYSOURCE','BINARY','EXTENSION','DATA'):
                rows.append({'name':value[0],'source':value[1],'type':value[2]})
            else:
                for child in value:walk(child)

    walk(ast.literal_eval(toc.read_text(encoding='utf-8')))
    save('build-table.json',rows)
    expression=re.compile(r'copyright|licen[sc]e|permission|public domain|\bBSD\b|\bGPL\b|\bMIT\b|Apache|Creative Commons|all rights reserved',re.I)
    scanned=[]
    for item in files:
        name=item['path']
        if name.startswith(('_internal/_tcl_data/','_internal/_tk_data/','_internal/tcl8/')):
            raw=(CANDIDATE/name).read_bytes()
            lines=raw.decode('utf-8',errors='replace').splitlines()
            hits=[{'line':n,'text':line} for n,line in enumerate(lines,1) if expression.search(line)]
            scanned.append({**item,'matches':hits})
    save('tcl-tk-file-scan.json',scanned)
    python=[]
    for row in rows:
        p=Path(row['source'])
        if row['type']=='PYMODULE' and p.is_file() and 'Python314' in row['source']:
            lines=p.read_text(encoding='utf-8',errors='replace').splitlines()
            hits=[{'line':n,'text':line} for n,line in enumerate(lines,1) if expression.search(line)]
            python.append({**row,'sha256':digest(p),'matches':hits})
    save('python-source-scan.json',python)
    print(json.dumps({'candidate_files':len(files),'tcl_tk_files_scanned':len(scanned),
        'tcl_tk_files_with_keywords':sum(bool(x['matches']) for x in scanned),
        'python_modules_scanned':len(python),'preserved_experiment_files':len(baseline['experiment'])},indent=2))


if __name__=='__main__':main()
