import unittest
import uiautomator2 as u2

from time import sleep
from kea2 import precondition, prob, KeaTestRunner, Options
from kea2.u2Driver import U2Driver


class Ewallet_Case(unittest.TestCase):

    # def setUp(self):
    #     self.d = u2.connect()

    @prob(0.7)  # The probability of executing the function when precondition is satisfied.
    @precondition(
        lambda self: self.d(resourceId='my.com.tngdigital.ewallet.uat:id/home_reload_tv_big').exists
    )
    def test_goToBills(self):
        """
        precond:
            In homepage
        action:
            go to Bills
        """
        self.d.swipe(100, 500, 100, 200)
        self.d.xpath('//*[@text="Bills"]').click()
        sleep(0.5)
        # 等待元素出现

    @prob(0.7)
    @precondition(
        lambda self: self.d(text="JomPAY").exists
        and self.d(text="Recent / Saved Bills")
    )
    def test_goToJompay(self):
        """
        precond:
            In Bills
        action:
            go to JomPAY
        """
        sleep(1)
        self.d.xpath('//*[@text="JomPAY"]').click()
        # Biller Code
        self.d.xpath('//android.widget.EditText').set_text("2030")
        # Ref-1
        self.d.xpath('(//android.widget.EditText)[2]').set_text("123")
        # amount
        self.d.xpath('(//android.widget.EditText)[4]').set_text("100")
        # Next
        self.d.xpath('//android.widget.Button').click()
        sleep(2)
        # Pay
        self.d.xpath('//android.widget.Button').click()
        # PIN
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/key_num_1"]').click()
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/key_num_1"]').click()
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/key_num_1"]').click()
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/key_num_2"]').click()
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/key_num_2"]').click()
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/key_num_2"]').click()
        #
        sleep(1)
        self.d.xpath('(//android.view.View)[14]').click()


    @prob(0.7)
    @precondition(
        lambda self: self.d(resourceId='my.com.tngdigital.ewallet.uat:id/h5_tv_title').exists
    )
    def test_h5_iv_nav_back(self):
        sleep(0.5)
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/h5_iv_nav_back"]').click()

    @prob(0.6)
    @precondition(
        lambda self: self.d(resourceId='my.com.tngdigital.ewallet.uat:id/titleContent').exists
    )
    def test_iv_back(self):
        sleep(0.5)
        self.d.xpath('//*[@resource-id="my.com.tngdigital.ewallet.uat:id/iv_back"]').click()


import os
import json

def get_config_from_env_or_file():
    """从环境变量或配置文件获取测试参数"""
    config = {}
    
    # 默认配置
    defaults = {
        'package_name': 'my.com.tngdigital.ewallet.uat',
        'device_serial': '10AE65042G000QS',
        'debug_mode': False,
        'driver_name': 'd',
        'max_steps': 100000000,
        'running_mins': 1,
        'throttle_ms': 200,
        'agent_type': 'u2'
    }
    
    # 尝试从配置文件加载
    config_file = 'kea2_runtime_config.json'
    if os.path.exists(config_file):
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                file_config = json.load(f)
                defaults.update(file_config)
        except Exception as e:
            print(f"Warning: Failed to load config file: {e}")
    
    # 从环境变量覆盖配置
    env_mappings = {
        'KEA2_PACKAGE_NAME': 'package_name',
        'KEA2_DEVICE_SERIAL': 'device_serial', 
        'KEA2_DEBUG_MODE': 'debug_mode',
        'KEA2_DRIVER_NAME': 'driver_name',
        'KEA2_MAX_STEPS': 'max_steps',
        'KEA2_RUNNING_MINUTES': 'running_mins',
        'KEA2_THROTTLE_MS': 'throttle_ms',
        'KEA2_AGENT_TYPE': 'agent_type'
    }
    
    for env_key, config_key in env_mappings.items():
        if env_key in os.environ:
            value = os.environ[env_key]
            # 类型转换
            if config_key in ['debug_mode']:
                defaults[config_key] = value.lower() in ('true', '1', 'yes')
            elif config_key in ['max_steps', 'running_mins', 'throttle_ms']:
                defaults[config_key] = int(value)
            else:
                defaults[config_key] = value
    
    return defaults

def check_installation():
    import os
    from pathlib import Path
    config = get_config_from_env_or_file()
    
    # 如果指定了设备序列号，使用指定的设备
    if config['device_serial']:
        d = u2.connect(config['device_serial'])
    else:
        d = u2.connect()
    d.stop_uiautomator()

if __name__ == "__main__":
    config = get_config_from_env_or_file()
    
    print(f"Kea2 测试配置:")
    print(f"  目标应用: {config['package_name']}")
    print(f"  设备序列号: {config['device_serial'] or '自动检测'}")
    print(f"  调试模式: {config['debug_mode']}")
    print(f"  最大步数: {config['max_steps']}")
    print(f"  运行时长: {config['running_mins']} 分钟")
    print(f"  操作间隔: {config['throttle_ms']} 毫秒")
    print(f"  测试引擎: {config['agent_type']}")
    print("-" * 50)
    
    check_installation()
    
    # 构建包名列表
    package_names = [config['package_name']] if config['package_name'] else []
    
    KeaTestRunner.setOptions(
        Options(
            debug=config['debug_mode'],
            driverName=config['driver_name'],
            Driver=U2Driver,
            packageNames=package_names,
            serial=config['device_serial'] if config['device_serial'] else None,
            maxStep=config['max_steps'],
            running_mins=config['running_mins'],
            throttle=config['throttle_ms'],
            agent=config['agent_type']
        )
    )
    unittest.main(testRunner=KeaTestRunner)
