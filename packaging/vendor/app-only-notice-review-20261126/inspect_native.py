"""Record positive native identities without loading DLLs or changing the candidate."""

import hashlib
import json
from pathlib import Path
import struct

import pefile
from PyInstaller.archive.readers import CArchiveReader

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
CANDIDATE=ROOT/'packaging/vendor/gui-ucrt-experiment-20261126/output-reviewed/AudioScribe'


def sha(data):
    """Hash original binary or section bytes."""
    return hashlib.sha256(data).hexdigest()


def main():
    """Check zlib's exported version literal and the actual windowed bootloader text."""
    path=CANDIDATE/'_internal/zlib1.dll';raw=path.read_bytes();pe=pefile.PE(data=raw)
    symbol=next(s for s in pe.DIRECTORY_ENTRY_EXPORT.symbols if s.name==b'zlibVersion')
    code=pe.get_data(symbol.address,16)
    assert code[:3]==b'\x48\x8d\x05' and code[7]==0xc3,code.hex()
    target=symbol.address+7+struct.unpack('<i',code[3:7])[0]
    version=pe.get_string_at_rva(target).decode('ascii')
    assert version=='1.3.1',version
    imports=[e.dll.decode() for e in pe.DIRECTORY_ENTRY_IMPORT]
    pe.close()
    executable=CANDIDATE/'AudioScribe.exe'
    bootloader=ROOT/'.venv-build/Lib/site-packages/PyInstaller/bootloader/Windows-64bit-intel/runw.exe'

    def text_hash(p):
        """Hash executable code independently of appended package/resources."""
        pe=pefile.PE(str(p))
        data=next(s.get_data() for s in pe.sections if s.Name.rstrip(b'\0')==b'.text')
        pe.close();return sha(data)

    assert text_hash(executable)==text_hash(bootloader)
    archive=CArchiveReader(str(executable))
    embedded=archive.open_embedded_archive('PYZ.pyz')
    modules=[n for n in embedded.toc if n.startswith(('PyInstaller','_pyi','pyi_'))]
    result={'zlib_DLL':{'path':path.relative_to(ROOT).as_posix(),'sha256':sha(raw),
        'zlibVersion_export_rva':symbol.address,'function_bytes':code.hex(),
        'returned_literal_rva':target,'returned_literal':version,
        'method':'Statically decoded x64 LEA RAX,[RIP+disp32]; RET; DLL never loaded/executed',
        'imports':imports},
        'Python_zlib_builtin':json.loads((ROOT/'packaging/vendor/gui-ucrt-experiment-20261126/runtime-review.json').read_bytes())['native_versions'],
        'bootloader':{'candidate_text_sha256':text_hash(executable),'runw_text_sha256':text_hash(bootloader),
            'text_equal':True,'wheel_bootloader_path':bootloader.relative_to(ROOT).as_posix()},
        'CArchive_members':list(archive.toc),'PyInstaller_PYZ_modules':modules}
    (HERE/'native-identities.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
