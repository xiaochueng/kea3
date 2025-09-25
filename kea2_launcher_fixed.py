#!/usr/bin/env python3
"""
Kea2 桌面启动器 - 修复版本
提供图形界面配置和启动Kea2测试，修复subprocess弹出cmd窗口问题
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import subprocess
import sys
import os
from pathlib import Path
import json

class Kea2Launcher:
    def __init__(self, root):
        self.root = root
        self.root.title("Ewallet 应用测试工具")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # 配置变量
        self.package_name = tk.StringVar(value="my.com.tngdigital.ewallet.uat")
        self.device_serial = tk.StringVar(value="")
        self.running_minutes = tk.IntVar(value=1)
        self.max_steps = tk.IntVar(value=1000)
        self.throttle_ms = tk.IntVar(value=100)
        self.debug_mode = tk.BooleanVar(value=False)
        self.driver_name = tk.StringVar(value="d")
        self.agent_type = tk.StringVar(value="u2")
        
        self.setup_ui()
        self.load_config()
        
    def setup_ui(self):
        """设置用户界面"""
        
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 创建Notebook用于分组配置
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 基本配置标签页
        basic_frame = ttk.Frame(notebook, padding="10")
        notebook.add(basic_frame, text="基本配置")
        
        # 应用包名
        ttk.Label(basic_frame, text="目标应用包名:").grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Entry(basic_frame, textvariable=self.package_name, width=50).grid(row=0, column=1, sticky=(tk.W, tk.E), pady=2, padx=(10, 0))
        
        # 设备序列号
        ttk.Label(basic_frame, text="设备序列号:").grid(row=1, column=0, sticky=tk.W, pady=2)
        device_frame = ttk.Frame(basic_frame)
        device_frame.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=2, padx=(10, 0))
        ttk.Entry(device_frame, textvariable=self.device_serial, width=40).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(device_frame, text="检测设备", command=self.detect_devices).pack(side=tk.RIGHT, padx=(5, 0))
        
        # 运行时长
        ttk.Label(basic_frame, text="运行时长(分钟):").grid(row=2, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(basic_frame, from_=1, to=60, textvariable=self.running_minutes, width=10).grid(row=2, column=1, sticky=tk.W, pady=2, padx=(10, 0))
        
        # 最大步数
        ttk.Label(basic_frame, text="最大测试步数:").grid(row=3, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(basic_frame, from_=100, to=10000000, textvariable=self.max_steps, width=15).grid(row=3, column=1, sticky=tk.W, pady=2, padx=(10, 0))
        
        # 操作间隔
        ttk.Label(basic_frame, text="操作间隔(毫秒):").grid(row=4, column=0, sticky=tk.W, pady=2)
        ttk.Spinbox(basic_frame, from_=50, to=2000, textvariable=self.throttle_ms, width=10).grid(row=4, column=1, sticky=tk.W, pady=2, padx=(10, 0))
        
        # 高级配置标签页
        advanced_frame = ttk.Frame(notebook, padding="10")
        notebook.add(advanced_frame, text="高级配置")
        
        # 调试模式
        ttk.Checkbutton(advanced_frame, text="启用调试模式", variable=self.debug_mode).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        # 驱动名称
        ttk.Label(advanced_frame, text="驱动名称:").grid(row=1, column=0, sticky=tk.W, pady=2)
        driver_combo = ttk.Combobox(advanced_frame, textvariable=self.driver_name, values=["d", "driver"], width=10, state="readonly")
        driver_combo.grid(row=1, column=1, sticky=tk.W, pady=2, padx=(10, 0))
        
        # 测试引擎
        ttk.Label(advanced_frame, text="测试引擎:").grid(row=2, column=0, sticky=tk.W, pady=2)
        agent_combo = ttk.Combobox(advanced_frame, textvariable=self.agent_type, values=["u2", "native"], width=10, state="readonly")
        agent_combo.grid(row=2, column=1, sticky=tk.W, pady=2, padx=(10, 0))
        
        # 添加说明标签
        ttk.Label(advanced_frame, text="说明:", font=("TkDefaultFont", 9, "bold")).grid(row=3, column=0, sticky=tk.W, pady=(10, 2))
        help_text = """• u2: 使用Kea2引擎 (推荐)
• native: 使用原生Fastbot引擎
• 驱动名称通常保持默认值 'd'"""
        ttk.Label(advanced_frame, text=help_text, font=("TkDefaultFont", 8), foreground="gray").grid(row=4, column=0, columnspan=2, sticky=tk.W, pady=2)
        
        # 配置网格权重
        basic_frame.columnconfigure(1, weight=1)
        advanced_frame.columnconfigure(1, weight=1)
        
        # 按钮区域
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Button(button_frame, text="保存配置", command=self.save_config).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="加载配置", command=self.load_config).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="开始测试", command=self.start_test).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="停止测试", command=self.stop_test).pack(side=tk.LEFT, padx=(0, 5))
        
        # 日志区域
        log_frame = ttk.LabelFrame(main_frame, text="运行日志", padding="5")
        log_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        notebook.rowconfigure(0, weight=1)
        
        self.test_process = None
        
    def log_message(self, message):
        """添加日志消息"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def detect_devices(self):
        """检测连接的设备"""
        try:
            # 使用STARTUPINFO隐藏控制台窗口
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = subprocess.SW_HIDE
            
            result = subprocess.run(
                ['adb', 'devices'], 
                capture_output=True, 
                text=True,
                startupinfo=startupinfo,
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # 跳过标题行
                devices = []
                for line in lines:
                    if line.strip() and '\tdevice' in line:
                        device_id = line.split('\t')[0]
                        devices.append(device_id)
                
                if devices:
                    if len(devices) == 1:
                        self.device_serial.set(devices[0])
                        self.log_message(f"检测到设备: {devices[0]}")
                    else:
                        # 多个设备，让用户选择
                        device_list = "\n".join(devices)
                        messagebox.showinfo("多个设备", f"检测到多个设备:\n{device_list}\n请手动选择一个设备序列号")
                else:
                    messagebox.showwarning("无设备", "未检测到连接的Android设备")
            else:
                messagebox.showerror("错误", "无法执行adb命令，请确保ADB已正确安装")
        except FileNotFoundError:
            messagebox.showerror("错误", "未找到adb命令，请安装Android SDK Platform Tools")
        except Exception as e:
            messagebox.showerror("错误", f"检测设备时出错: {str(e)}")
    
    def save_config(self):
        """保存配置到文件"""
        config = {
            'package_name': self.package_name.get(),
            'device_serial': self.device_serial.get(),
            'running_minutes': self.running_minutes.get(),
            'max_steps': self.max_steps.get(),
            'throttle_ms': self.throttle_ms.get(),
            'debug_mode': self.debug_mode.get(),
            'driver_name': self.driver_name.get(),
            'agent_type': self.agent_type.get()
        }
        
        try:
            with open('kea2_config.json', 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            self.log_message("配置已保存到 kea2_config.json")
        except Exception as e:
            messagebox.showerror("错误", f"保存配置失败: {str(e)}")
    
    def load_config(self):
        """从文件加载配置"""
        try:
            if os.path.exists('kea2_config.json'):
                with open('kea2_config.json', 'r', encoding='utf-8') as f:
                    config = json.load(f)
                
                self.package_name.set(config.get('package_name', ''))
                self.device_serial.set(config.get('device_serial', ''))
                self.running_minutes.set(config.get('running_minutes', 1))
                self.max_steps.set(config.get('max_steps', 1000))
                self.throttle_ms.set(config.get('throttle_ms', 100))
                self.debug_mode.set(config.get('debug_mode', False))
                self.driver_name.set(config.get('driver_name', 'd'))
                self.agent_type.set(config.get('agent_type', 'u2'))
                
                self.log_message("配置已从 kea2_config.json 加载")
        except Exception as e:
            self.log_message(f"加载配置失败: {str(e)}")
    
    def start_test(self):
        """开始测试"""
        if self.test_process and self.test_process.poll() is None:
            messagebox.showwarning("警告", "测试已在运行中")
            return
        
        if not self.package_name.get().strip():
            messagebox.showerror("错误", "请输入目标应用包名")
            return
        
        self.save_config()  # 自动保存配置
        
        # 在新线程中运行测试
        test_thread = threading.Thread(target=self._run_test)
        test_thread.daemon = True
        test_thread.start()
    
    def _run_test(self):
        """在后台运行测试"""
        try:
            self.status_var.set("正在运行测试...")
            self.log_message("=" * 50)
            self.log_message("开始Ewallet测试")
            self.log_message(f"目标应用: {self.package_name.get()}")
            self.log_message(f"设备: {self.device_serial.get() or '自动检测'}")
            self.log_message(f"运行时长: {self.running_minutes.get()} 分钟")
            self.log_message(f"最大步数: {self.max_steps.get()}")
            self.log_message(f"操作间隔: {self.throttle_ms.get()} 毫秒")
            self.log_message(f"调试模式: {self.debug_mode.get()}")
            self.log_message(f"驱动名称: {self.driver_name.get()}")
            self.log_message(f"测试引擎: {self.agent_type.get()}")
            self.log_message("=" * 50)
            
            # 构建命令
            cmd = ['Kea2-Desktop.exe']
            
            # 设置环境变量
            env = os.environ.copy()
            env['KEA2_PACKAGE_NAME'] = self.package_name.get()
            env['KEA2_DEVICE_SERIAL'] = self.device_serial.get()
            env['KEA2_RUNNING_MINUTES'] = str(self.running_minutes.get())
            env['KEA2_MAX_STEPS'] = str(self.max_steps.get())
            env['KEA2_THROTTLE_MS'] = str(self.throttle_ms.get())
            env['KEA2_DEBUG_MODE'] = str(self.debug_mode.get())
            env['KEA2_DRIVER_NAME'] = self.driver_name.get()
            env['KEA2_AGENT_TYPE'] = self.agent_type.get()
            
            # 使用STARTUPINFO隐藏控制台窗口
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = subprocess.SW_HIDE
            
            # 启动测试进程
            self.test_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                env=env,
                bufsize=1,
                universal_newlines=True,
                startupinfo=startupinfo,
                creationflags=subprocess.CREATE_NO_WINDOW
            )
            
            # 实时读取输出
            for line in iter(self.test_process.stdout.readline, ''):
                if line:
                    self.log_message(line.rstrip())
            
            self.test_process.wait()
            
            if self.test_process.returncode == 0:
                self.log_message("测试完成")
                self.status_var.set("测试完成")
            else:
                self.log_message(f"测试异常结束，退出码: {self.test_process.returncode}")
                self.status_var.set("测试异常结束")
                
        except Exception as e:
            self.log_message(f"运行测试时出错: {str(e)}")
            self.status_var.set("测试出错")
    
    def stop_test(self):
        """停止测试"""
        if self.test_process and self.test_process.poll() is None:
            self.test_process.terminate()
            self.log_message("正在停止测试...")
            self.status_var.set("正在停止...")
        else:
            messagebox.showinfo("信息", "没有正在运行的测试")

def main():
    root = tk.Tk()
    app = Kea2Launcher(root)
    root.mainloop()

if __name__ == "__main__":
    main()
