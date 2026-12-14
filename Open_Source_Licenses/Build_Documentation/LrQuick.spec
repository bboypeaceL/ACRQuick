# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('Open_Source_Licenses', 'Open_Source_Licenses')],
    hiddenimports=['pynput.keyboard._darwin', 'pynput.mouse._darwin'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'PySide6.QtPdf',
        'PySide6.QtPdfWidgets',
        'PySide6.QtQml',
        'PySide6.QtQuick',
        'PySide6.QtQuickWidgets',
        'PySide6.QtQuickControls2',
        'PySide6.QtVirtualKeyboard',
        'PySide6.QtWebEngineCore',
        'PySide6.QtWebEngineWidgets',
    ],
    module_collection_mode={
        'pynput': 'py',
        'PySide6': 'py',
        'shiboken6': 'py',
    },
    noarchive=False,
    optimize=0,
)

# LrQuick Qt optimization
excluded_qt = (
    "libqpdf.dylib",
    "libqtvirtualkeyboardplugin.dylib",
    "QtPdf",
    "QtVirtualKeyboard",
    "QtVirtualKeyboardQml",
    "QtQuick",
    "QtQml",
    "QtQmlMeta",
    "QtQmlModels",
    "QtQmlWorkerScript",
)

def keep_qt_entry(entry):
    path = entry[0]
    if path.startswith("Open_Source_Licenses/"):
        return True
    return not any(
        name in path for name in excluded_qt
    )

a.binaries = [
    entry for entry in a.binaries
    if keep_qt_entry(entry)
]

a.datas = [
    entry for entry in a.datas
    if keep_qt_entry(entry)
]

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='LrQuick',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='LrQuick',
)
app = BUNDLE(
    coll,
    name='LrQuick.app',
    icon='LrQuick.icns',
    bundle_identifier='com.lrquick.app',
    info_plist={
        'LSUIElement': True,
        'CFBundleDisplayName': 'LrQuick',
        'CFBundleShortVersionString': '1.0.0',
        'CFBundleVersion': '12',
    },
)
