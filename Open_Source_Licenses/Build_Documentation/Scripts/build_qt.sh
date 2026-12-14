#!/bin/bash
set -euo pipefail

ROOT="${1:-$HOME/Desktop/LrQuick_SourceBuild}"
VERSION="6.12.1"

SOURCE="$ROOT/sources/qt-everywhere-src-$VERSION"
BUILD="$ROOT/build/qt-$VERSION"
INSTALL="$ROOT/install/qt-$VERSION"

mkdir -p "$BUILD" "$INSTALL" "$ROOT/logs"

cd "$BUILD"

"$SOURCE/configure" \
  -prefix "$INSTALL" \
  -opensource \
  -confirm-license \
  -release \
  -shared \
  -nomake examples \
  -nomake tests \
  -submodules qtbase,qtsvg,qtimageformats \
  -- -DCMAKE_OSX_ARCHITECTURES=arm64 \
  2>&1 | tee "$ROOT/logs/qt-configure.log"

cmake --build "$BUILD" --parallel 6 \
  2>&1 | tee "$ROOT/logs/qt-build.log"

cmake --install "$BUILD" \
  2>&1 | tee "$ROOT/logs/qt-install.log"
