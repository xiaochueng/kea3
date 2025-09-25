# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = [('./kea2/assets/fastbot-thirdpart.jar', 'kea2/assets/'), ('./kea2/assets/framework.jar', 'kea2/assets/'), ('./kea2/assets/kea2-thirdpart.jar', 'kea2/assets/'), ('./kea2/assets/monkeyq.jar', 'kea2/assets/'), ('./kea2/assets/quicktest.py', 'kea2/assets/'), ('./kea2/assets/fastbot_libs', 'kea2/assets/fastbot_libs'), ('./kea2/assets/fastbot_configs', 'kea2/assets/fastbot_configs'), ('./kea2/templates', 'kea2/templates'), ('C:\\Users\\g000115\\Programs\\python38\\lib\\site-packages\\uiautomator2\\assets', 'uiautomator2/assets')]
binaries = []
hiddenimports = ['uiautomator2', 'uiautomator2.session', 'uiautomator2.device', 'uiautomator2.watcher', 'uiautomator2.xpath', 'uiautomator2.utils', 'adbutils', 'adbutils.adb', 'adbutils.device', 'rtree', 'rtree.index', 'jinja2', 'jinja2.ext', 'packaging', 'packaging.version', 'kea2', 'kea2.keaUtils', 'kea2.u2Driver', 'kea2.absDriver', 'unittest', 'unittest.main', 'time', 'pathlib', 'subprocess', 'threading', 'json', 'xml.etree.ElementTree', 'requests', 'urllib3', 'PIL', 'PIL.Image', 'cv2', 'numpy']
tmp_ret = collect_all('uiautomator2')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('adbutils')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('rtree')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
tmp_ret = collect_all('kea2')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]


a = Analysis(
    ['quickstart.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Kea2-Desktop',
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
    name='Kea2-Desktop',
)
