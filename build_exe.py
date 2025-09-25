#!/usr/bin/env python3
"""
Kea2 Windows客户端打包脚本
使用PyInstaller将Kea2项目打包成Windows可执行文件
"""

import os
import sys
import subprocess
from pathlib import Path

def install_pyinstaller():
    """安装PyInstaller"""
    try:
        import PyInstaller
        print("PyInstaller已安装")
    except ImportError:
        print("正在安装PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])

def build_exe():
    """构建exe文件"""
    
    # 项目根目录
    project_root = Path(__file__).parent
    
    # 入口文件
    entry_script = project_root / "quickstart.py"
    
    # 输出目录
    dist_dir = project_root / "dist"
    build_dir = project_root / "build"
    
    # PyInstaller命令参数
    cmd = [
        "pyinstaller",
        "--name=Kea2-Desktop",
        "--onedir",  # 使用onedir模式避免资源文件问题
        "--windowed",  # Windows GUI应用
        "--noconfirm",  # 覆盖已存在的文件
        f"--distpath={dist_dir}",
        f"--workpath={build_dir}",
        
        # 添加数据文件 - JAR文件
        f"--add-data={project_root}/kea2/assets/fastbot-thirdpart.jar;kea2/assets/",
        f"--add-data={project_root}/kea2/assets/framework.jar;kea2/assets/",
        f"--add-data={project_root}/kea2/assets/kea2-thirdpart.jar;kea2/assets/",
        f"--add-data={project_root}/kea2/assets/monkeyq.jar;kea2/assets/",
        f"--add-data={project_root}/kea2/assets/quicktest.py;kea2/assets/",
        
        # 添加SO库文件
        f"--add-data={project_root}/kea2/assets/fastbot_libs;kea2/assets/fastbot_libs",
        
        # 添加配置文件
        f"--add-data={project_root}/kea2/assets/fastbot_configs;kea2/assets/fastbot_configs",
        
        # 添加模板文件
        f"--add-data={project_root}/kea2/templates;kea2/templates",
        
        # 添加uiautomator2资源文件
        "--add-data=C:\\Users\\g000115\\Programs\\python38\\lib\\site-packages\\uiautomator2\\assets;uiautomator2/assets",
        
        # 隐藏导入的模块
        "--hidden-import=uiautomator2",
        "--hidden-import=uiautomator2.session",
        "--hidden-import=uiautomator2.device",
        "--hidden-import=uiautomator2.watcher",
        "--hidden-import=uiautomator2.xpath",
        "--hidden-import=uiautomator2.utils",
        "--hidden-import=adbutils",
        "--hidden-import=adbutils.adb",
        "--hidden-import=adbutils.device",
        "--hidden-import=rtree",
        "--hidden-import=rtree.index",
        "--hidden-import=jinja2",
        "--hidden-import=jinja2.ext",
        "--hidden-import=packaging",
        "--hidden-import=packaging.version",
        "--hidden-import=kea2",
        "--hidden-import=kea2.keaUtils",
        "--hidden-import=kea2.u2Driver",
        "--hidden-import=kea2.absDriver",
        "--hidden-import=unittest",
        "--hidden-import=unittest.main",
        "--hidden-import=time",
        "--hidden-import=pathlib",
        "--hidden-import=subprocess",
        "--hidden-import=threading",
        "--hidden-import=json",
        "--hidden-import=xml.etree.ElementTree",
        "--hidden-import=requests",
        "--hidden-import=urllib3",
        "--hidden-import=PIL",
        "--hidden-import=PIL.Image",
        "--hidden-import=cv2",
        "--hidden-import=numpy",
        
        # 收集所有子模块
        "--collect-all=uiautomator2",
        "--collect-all=adbutils",
        "--collect-all=rtree",
        "--collect-all=kea2",
        
        str(entry_script)
    ]
    
    print("开始构建Kea2 Windows客户端...")
    print("命令:", " ".join(cmd))
    
    try:
        subprocess.check_call(cmd)
        print(f"\n[SUCCESS] 构建成功！")
        print(f"可执行文件位置: {dist_dir / 'Kea2-Desktop' / 'Kea2-Desktop.exe'}")
        print(f"完整应用目录: {dist_dir / 'Kea2-Desktop'}")
        
        # 创建启动脚本
        create_launcher_script(dist_dir / 'Kea2-Desktop')
        
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] 构建失败: {e}")
        return False
    
    return True

def create_launcher_script(app_dir):
    """创建启动脚本"""
    launcher_script = app_dir / "start_kea2.bat"
    
    script_content = """@echo off
echo Starting Kea2 Desktop Application...
echo.
echo Please make sure:
echo 1. Android device is connected via USB
echo 2. USB debugging is enabled
echo 3. ADB is properly configured
echo.
pause
Kea2-Desktop.exe
pause
"""
    
    with open(launcher_script, 'w', encoding='utf-8') as f:
        f.write(script_content)
    
    print(f"[SUCCESS] 创建启动脚本: {launcher_script}")

def create_readme():
    """创建使用说明"""
    readme_content = """# Kea2 Windows桌面客户端

## 简介
Kea2是一个移动应用模糊测试工具，融合了自动化UI测试与人工脚本，结合Fastbot和uiautomator2技术。

## 使用前准备
1. **Android设备准备**
   - 启用开发者选项
   - 开启USB调试
   - 通过USB连接到电脑

2. **ADB环境**
   - 确保ADB已正确安装并配置
   - 运行 `adb devices` 确认设备已连接

## 运行方式
1. 双击 `start_kea2.bat` 启动应用
2. 或直接运行 `Kea2-Desktop.exe`

## 配置说明
在运行前，请根据需要修改以下配置：
- `PACKAGE_NAME`: 目标应用包名
- `serial`: 设备序列号
- `maxStep`: 最大测试步数
- `running_mins`: 运行时长（分钟）
- `throttle`: 操作间隔（毫秒）

## 注意事项
- 首次运行可能需要较长时间初始化
- 确保目标应用已安装在测试设备上
- 建议在测试前备份重要数据

## 技术支持
如遇问题，请检查：
1. 设备连接状态
2. ADB环境配置
3. 目标应用是否正确安装
"""
    
    readme_file = Path(__file__).parent / "dist" / "Kea2-Desktop" / "README.md"
    readme_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(readme_file, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print(f"[SUCCESS] 创建使用说明: {readme_file}")

if __name__ == "__main__":
    print("Kea2 Windows客户端构建工具")
    print("=" * 50)
    
    # 安装PyInstaller
    install_pyinstaller()
    
    # 构建exe
    if build_exe():
        create_readme()
        print("\n[SUCCESS] Kea2 Windows客户端构建完成！")
        print("请查看 dist/Kea2-Desktop 目录")
    else:
        print("\n[ERROR] 构建失败，请检查错误信息")
