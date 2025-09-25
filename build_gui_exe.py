#!/usr/bin/env python3
"""
将GUI启动器也打包成独立的exe文件
"""

import os
import sys
import subprocess
from pathlib import Path

def build_gui_exe():
    """构建GUI启动器的exe文件"""
    
    # 项目根目录
    project_root = Path(__file__).parent
    dist_dir = project_root / "dist" / "Kea2-Desktop"
    
    # GUI启动器路径 - 使用修复版本
    gui_launcher = project_root / "kea2_launcher_fixed.py"
    
    if not gui_launcher.exists():
        print(f"[ERROR] GUI启动器不存在: {gui_launcher}")
        return False
    
    # PyInstaller命令参数
    cmd = [
        "pyinstaller",
        "--name=Kea2-GUI-Launcher",
        "--onefile",  # 单文件模式
        "--windowed",  # Windows GUI应用，不显示控制台
        "--noconfirm",  # 覆盖已存在的文件
        f"--distpath={dist_dir}",
        f"--workpath={project_root}/build_gui",
        
        # 隐藏导入
        "--hidden-import=tkinter",
        "--hidden-import=tkinter.ttk",
        "--hidden-import=tkinter.scrolledtext",
        "--hidden-import=tkinter.messagebox",
        "--hidden-import=threading",
        "--hidden-import=subprocess",
        "--hidden-import=json",
        "--hidden-import=os",
        "--hidden-import=pathlib",
        
        str(gui_launcher)
    ]
    
    print("开始构建GUI启动器exe...")
    print("命令:", " ".join(cmd))
    
    try:
        subprocess.check_call(cmd)
        print(f"\n[SUCCESS] GUI启动器构建成功！")
        print(f"GUI启动器: {dist_dir / 'Kea2-GUI-Launcher.exe'}")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] GUI启动器构建失败: {e}")
        return False

def create_standalone_launcher():
    """创建完全独立的启动脚本"""
    dist_dir = Path(__file__).parent / "dist" / "Kea2-Desktop"
    
    # 创建独立的GUI启动脚本
    gui_launcher_bat = dist_dir / "start_kea2_gui_standalone.bat"
    gui_content = """@echo off
chcp 65001 >nul
title Kea2 GUI启动器 - 独立版本

echo ========================================
echo    Kea2 移动应用测试工具 - GUI版本
echo ========================================
echo.

echo [信息] 正在启动Kea2 GUI界面（独立版本）...
echo 此版本不需要系统Python环境
echo.

REM 启动独立的GUI程序
start "Kea2 GUI" Kea2-GUI-Launcher.exe

echo [信息] GUI启动完成！
echo 如果没有看到GUI窗口，请检查任务栏
echo.
pause
"""
    
    with open(gui_launcher_bat, 'w', encoding='utf-8') as f:
        f.write(gui_content)
    
    print(f"[SUCCESS] 创建独立GUI启动脚本: {gui_launcher_bat}")

if __name__ == "__main__":
    print("Kea2 GUI启动器独立打包工具")
    print("=" * 50)
    
    if build_gui_exe():
        create_standalone_launcher()
        print("\n[SUCCESS] GUI启动器独立打包完成！")
        print("现在可以使用 start_kea2_gui_standalone.bat 启动GUI，无需Python环境")
    else:
        print("\n[ERROR] 打包失败，请检查错误信息")
