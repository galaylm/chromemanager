# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['chrome_manager.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('app.ico', '.'),
        (r'C:\Users\Administrator\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\sv_ttk', 'sv_ttk'),
        ('README.md', '.'),
        ('settings.json', '.') if os.path.exists('settings.json') else None,
    ],
    hiddenimports=['sv_ttk', 'keyboard', 'mouse', 'win32gui', 'win32process', 'win32con', 'win32api', 'win32com.client', 'json', 'requests', 'math', 'ctypes', 'threading', 'time', 'webbrowser', 're', 'traceback', 'wmi', 'pythoncom', 'concurrent.futures', 'winreg', 'win11toast'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

# 移除None值
a.datas = [x for x in a.datas if x is not None]

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [('app.manifest', 'app.manifest', 'DATA')],
    name='chrome_manager',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,  # 禁用UPX压缩，防止被杀毒软件误报
    console=False,
    icon=['app.ico'],
    manifest="app.manifest",
    uac_admin=True,  # 添加UAC管理员请求
    uac_uiaccess=False,
    disable_windowed_traceback=False,
)
