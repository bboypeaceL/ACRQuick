#!/bin/bash
set -euo pipefail

ROOT="${1:-$HOME/Desktop/LrQuick_SourceBuild}"
VERSION="6.12.1"

SOURCE="$ROOT/sources/pyside-setup-everywhere-src-$VERSION"
QT_INSTALL="$ROOT/install/qt-$VERSION"
QT_SOURCE="$ROOT/sources/qt-everywhere-src-$VERSION"

export LLVM_INSTALL_DIR="$(brew --prefix llvm@21)"

mkdir -p "$ROOT/logs"

source "$ROOT/.venv/bin/activate"

cd "$SOURCE"

python -m pip install -r requirements.txt

python setup.py build \
  --qtpaths="$QT_INSTALL/bin/qtpaths6" \
  --qt-src-dir="$QT_SOURCE" \
  --macos-arch=arm64 \
  --module-subset=Core,Gui,Widgets,Network,DBus,OpenGL,Svg \
  --parallel=6 \
  --standalone \
  --ignore-git \
  --disable-numpy-support \
  --no-qt-tools \
  2>&1 | tee "$ROOT/logs/pyside-build.log"
