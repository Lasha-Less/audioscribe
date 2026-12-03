# FFmpeg compiler-runtime permission evidence

Review: 2026-11-24. **F2 is complete at permission-material and applicability-review
scope.** F3 notice staging is now complete. Source delivery, including the separate
unused macOS-source caveat, remains F4. Overall FFmpeg completion/release approval
is unchanged and false.

The detailed record is `compiler_runtime_permission_review_2026_11_24` in
[ffmpeg-materials.json](ffmpeg-materials.json). Original responses, notices,
archive-member provenance and measured hashes are retained under ignored
`packaging/vendor/redistribution/ffmpeg-runtime-20261124/`.

## Rust: exact runtime identity

The build log identifies rustc/Cargo **1.99.1** at lines 46261/46258. More strongly,
the distributed `avcodec-62.dll` contains source-path markers for full Rust commit
`58cf8f9c35b355199727627d07ae34a4e2846d67`. That matches both the official 1.99.1
release tag and the Rust distribution manifest's rustc/rust-std commit.

The log's `55-rustdedup` stage transforms objects from the librsvg static archive.
**Seventeen unique runtime rlib artifact identifiers match** the official
`x86_64-pc-windows-gnu` standard-library distribution. They include:

- `std`, `core`, `alloc`, `panic_unwind`, `unwind`, `compiler_builtins` and two
  rustc standard-workspace adapters;
- runtime support crates addr2line, adler2, gimli, hashbrown, libc, memchr,
  miniz_oxide, object and rustc_demangle.

Different same-name Cargo dependency objects are not conflated with these
runtime artifacts. Final-link retention of every object is not claimed; the
positive source-commit and artifact matches support this deliberately broader
permission collection without proving the smallest embedded subset.

The nine FFmpeg/FFprobe executables/DLLs were inspected read-only. Their imports
do not require separate GCC/Rust runtime DLLs. This corroborates static runtime
packaging; absence of an import is not used as sole proof of a particular
implementation's inclusion or exclusion.

## Rust: applicable original documents obtained

The official manifest dated **2026-10-15** supplies these artifact checksums:

| Original carrier | Verified SHA-256 | Why retained |
| --- | --- | --- |
| rust-std-1.99.1-x86_64-pc-windows-gnu.tar.xz | `b17e3bc962ff24b3bc47a750d838defed85b280746250e3a3ad029e6c1a29dd7` | Matching Windows runtime, version/commit and first-party permission files. |
| rustc-1.99.1-x86_64-unknown-linux-gnu.tar.xz | `2ff05ff9c08a90861e7f6e4065b40a8b87463b4576186fd613871c3e37f2091f` | Official generated permission packets, not compiler installation. |

Both originals remain intact. Only notice/version metadata was extracted; no
compiler was installed or executed. **No full compiler sources were collected.**

The exact [Rust COPYRIGHT](https://github.com/rust-lang/rust/blob/58cf8f9c35b355199727627d07ae34a4e2846d67/COPYRIGHT)
directs recipients to generated copyright packets. Its exact bootstrap
`dist.rs`, lines 651-669, puts these and the REUSE licence directory in the
rustc binary component, not the separate rust-std component. That is why the
compiler binary archive was needed solely as a notice carrier.

Retained unchanged:

- First-party COPYRIGHT, LICENSE-MIT and LICENSE-APACHE.
- Generated `COPYRIGHT-library.html`, SHA-256
  `5647be074c8edf7339fd863055923a8fc80bc5610a8d4661ec3b767b9d392c27`.
- The broader generated `COPYRIGHT.html`, SHA-256
  `d518ae2d76bc7a1f0cbf0069b8deafb56efc39c2614cab74a859ef0b467f8373`.
- The accompanying upstream `share/doc/rust/licenses/` texts. The generated
  packets contain their own detailed notices; the larger packet includes
  compiler/other-target material and is clearly labelled a superset, not a claim
  that AudioScribe ships the compiler or every listed component.

### Exact runtime supplements

The upstream packets are not treated as automatically complete. The exact
`library/Cargo.lock` identifies three runtime versions not explicitly present
in either generated HTML packet:

| Runtime input | Evidence and collected material |
| --- | --- |
| addr2line 0.27.1 | Exact original crate matched the Rust library lock checksum; two packaged permission documents preserved. |
| memchr 2.8.3 | Same verification; two original documents preserved. |
| miniz_oxide 0.9.1 | Same verification; four original permission-related documents preserved. |

All eight original files and archive checksums/URLs/member paths are in the
record. No alternate versions or invented copyright notices were substituted.

For **compiler_builtins 0.1.160**, the exact Rust source tree's manifest and
`library/compiler-builtins/LICENSE.txt` supply the explicit combined terms:
MIT **AND** Apache-2.0 WITH LLVM-exception, plus the additional MIT/Apache choice
identified by the manifest. This must not be simplified to a blanket OR.
The unchanged licence is SHA-256
`ab6eec6caf0fa5775e411c7a8bc6a45c4ef2956b0980b157ab74fc5cd62a928b`.

Its expressly referenced libm licence was collected from the same Rust commit.
The referenced compiler-rt credits were collected from Rust's pinned LLVM commit
`1b9c0d5ff9bbe7634aead059efe6b11a7eeba145`, rather than a mutable `main` URL.
These preserve the supplied original copyrights/permission terms and LLVM
exception. The normal Rust project copyright is retained with the broad packet.

### Unwind/native support scope

The version-pinned `windows_gnu.rs` selects **gcc_eh** and static pthread for
statically linked Rust crates. The unwind wrapper's source/manifest is retained.
This supports the GCC/MinGW unwind path for this target; it does not justify
adding an unrelated LLVM-libunwind source requirement merely because the wrapper
has a module called libunwind. Existing MinGW/winpthreads source and permission
materials remain recorded separately. Self-contained CRT files present in the
official Rust runtime archive are not individually declared incorporated merely
because they are available there.

## GCC 16.2.0: permissions and applicability

The exact dependency-image job identifies target GCC/G++ **16.2.0**, separately
from Ubuntu Linux-host GCC 15.2.0. The pinned ct-ng configuration selects GCC's
16.2.0 release source. The Windows base recipe supplies `-static-libgcc` and
`-static-libstdc++`; the Rust target rule also supplies static GCC unwind support.
All nine distributed FFmpeg/FFprobe executables/DLLs contain the target compiler
marker. That marker is not presented as a per-DLL inventory of libgcc/libstdc++
routines; the recorded static link configuration is the additional basis.

Original texts were obtained from GCC's exact release tag, resolved to commit
`78d4ac73dd391005b895a6148cd9831e28e1208b` in its upstream mirror:

| Material | SHA-256 |
| --- | --- |
| COPYING3 | `8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903` |
| COPYING.RUNTIME, Exception 3.1 | `9d6b43ce4d8de0c878bf16b54d8e7a10d9bd42b75178153e3af6a815bdc90f74` |

Four small original runtime files provide **file-level exception witnesses**:
`libgcc/libgcc2.c`, `libgcc/unwind-seh.c`,
`libstdc++-v3/libsupc++/eh_personality.cc` and `eh_alloc.cc`. Each explicitly
grants Runtime Library Exception 3.1 and refers to COPYING3/COPYING.RUNTIME.
Their exact URLs, full unchanged bytes and SHA-256 hashes are recorded. Only
these witnesses were collected, not full compiler sources.

### Exception condition review

[GCC's official explanation/text](https://gcc.gnu.org/onlinedocs/libstdc++/manual/license.html)
permits target-code combinations with independent modules when generated by
eligible compilation processes. The recorded ordinary GCC, GNU-binutils,
Rust/LLVM and native-assembly process supports that condition. The reviewed
recipes/log do not select a non-GPL-compatible processor for GCC intermediate
representations. Merely observing a compiler version would not have sufficed;
the release file notices, actual flags and process records supply the added
applicability evidence.

This is a documentary review on the held build provenance, not forensic
attestation of every hidden upstream action. Reassess if the runtime or pipeline
changes. A configured library such as libgomp is not automatically a shipped
component merely because the compiler can build it.

The supported exception route does **not** impose full GCC source delivery for
these runtime combinations. It also does not remove the independent FFmpeg or
other library terms. Retaining full GPL/exception texts and original witness
notices is a practical traceability choice; it is not a new requirement to prove
every linked routine or redistribute the compiler itself.

## Completion and remaining scope

- **F2 complete:** no specific permission document or exception-applicability
  condition remains unresolved within the recorded Rust/GCC runtime scope.
- **F3 complete:** this packet is included in the self-contained staged
  `ffmpeg/NOTICES.html`, preserving original-byte downloads, all provenance,
  copyright/patent/NOTICE conditions and clear replacement directions. Source
  access remains explicitly provisional until F4; no ZIP was assembled.
  Exact tool output also confirms a `-lgomp` link input, and its exact-release
  GPL/RLE3.1 header is now included as a bounded applicability witness.
- **F4 open and unchanged:** exact source handoff and the separate source-copy
  interpretation for the four proven macOS-only packages. No search/contact for
  those packages was reopened.

Archive publisher-hash, extracted-byte, dependency-version, artifact-ID,
binary-marker, import and preservation checks were performed. No application
tests, GUI checks, installs, rebuilds, release archives or messages occurred.
Overall FFmpeg completeness remains false. Only the F3 notice role advanced;
the complete-source role remains unreviewed. **Next: complete F4.**
