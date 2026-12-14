ACRQuick v1.0.0
Reused Third-Party Library Build Instructions

The historical build procedure below documents
the source-built libraries reused by ACRQuick.
Historical LrQuick test results remain identified
as such and are not ACRQuick test results.

For ACRQuick packaging, see ACRQuick.spec.

LrQuick v1.0.0
Third-Party Library Build Instructions

Build date: 2026-12-10
Target platform: macOS ARM64

1. Build environment

- Xcode 27.2
- macOS SDK 27.2
- Apple Clang 21.0.0.21000401
- CMake 4.5.1
- Ninja 1.13.2
- LLVM 21.1.8
- Python 3.15.2
- PyInstaller 6.22.3

2. Required source archives

- qt-everywhere-src-6.12.1.tar.xz
- pyside-setup-everywhere-src-6.12.1.zip
- pynput-1.8.2.tar.gz

See ../SOURCE_CODE.txt for download information.
See ../SHA256SUMS.txt for source archive checksums.

3. Environment preparation

Install Xcode and Homebrew.
Install CMake, Ninja and LLVM:

brew install cmake ninja llvm@21

Create a working directory:

ROOT="$HOME/Desktop/LrQuick_SourceBuild"
mkdir -p "$ROOT/sources" "$ROOT/build"
mkdir -p "$ROOT/install" "$ROOT/logs"

Extract the Qt and PySide6 source archives
into the sources directory.

Using Python 3.15.2, create the build environment:

python3.15 -m venv "$ROOT/.venv"

4. Build order

From the Build_Documentation directory:

bash Scripts/build_qt.sh "$ROOT"
bash Scripts/build_pyside.sh "$ROOT"
"$ROOT/.venv/bin/python" Scripts/prepare_standalone.py "$ROOT"

5. Standalone packaging

The upstream PySide6 packaging process reported
errors when copying macOS framework symbolic links.

Missing framework binary symbolic links were restored
using the procedure in prepare_standalone.py.

No upstream Qt or PySide6 source-code patches
were applied during the recorded build.

6. Build configuration and SBOM

See qt-config.summary for the actual Qt configuration.

The SBOM directory contains SPDX documents generated
during the Qt build for qtbase, qtimageformats and qtsvg.

These documents describe the build configuration and
may include components not distributed with LrQuick.

7. Verification

The self-built libraries were successfully imported
and used in standalone GUI tests.

The packaged LrQuick application was tested successfully.

Executable code sections of 34 bundled Qt, PySide6
and Shiboken6 binaries matched the self-built binaries.

101 Mach-O binaries were checked for non-system
absolute dependency paths and unexpected RPATH entries.
No issues were reported within the scope of these checks.

Replacement of QtCore with the original self-built
binary and local ad-hoc re-signing were tested successfully.

8. Limitations

The supplied scripts document the successful build
procedure. Their syntax has been checked.

A complete fresh rebuild using these scripts has
not been independently tested.

Bit-for-bit reproducibility is not claimed.

See ../LIBRARY_REPLACEMENT.txt for instructions
on replacing compatible LGPL libraries.
