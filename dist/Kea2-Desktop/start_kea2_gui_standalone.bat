@echo off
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
