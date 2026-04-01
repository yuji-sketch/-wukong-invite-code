#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
悟空邀请码自动获取工具
功能：后台无头模式获取悟空 APP 邀请码，支持本地语音播报和剪贴板复制
"""

import os
import sys
import json
import time
import subprocess
from datetime import datetime

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("❌ 错误：请先安装 playwright")
    print("运行：pip install playwright")
    sys.exit(1)

# 加载配置
CONFIG_FILE = "config.json"
DEFAULT_CONFIG = {
    "wukong": {
        "invite_code_timeout_minutes": 7,
        "check_interval_seconds": 0
    },
    "notification": {
        "send_to_dingtalk": False,
        "copy_to_clipboard": True,
        "notify_all": False
    }
}

def load_config():
    """加载配置文件"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        # 创建默认配置
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(DEFAULT_CONFIG, f, indent=2, ensure_ascii=False)
        return DEFAULT_CONFIG

def speak_notification(message):
    """Windows 本地语音播报"""
    try:
        # 使用 PowerShell System.Speech
        ps_script = f"""
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.Volume = 100
$synth.Rate = 0
$synth.Speak("{message}")
"""
        subprocess.run(
            ["powershell", "-ExecutionPolicy", "Bypass", "-Command", ps_script],
            capture_output=True,
            timeout=10
        )
        print(f"🔊 语音播报：{message}")
    except Exception as e:
        print(f"⚠️ 语音播报失败：{e}")

def clear_clipboard():
    """清空剪贴板"""
    try:
        subprocess.run(
            ["powershell", "-Command", "Set-Clipboard -Value $([char]0)"],
            capture_output=True
        )
        print("🗑️ 已清空剪贴板")
    except Exception as e:
        print(f"⚠️ 清空剪贴板失败：{e}")

def copy_to_clipboard(text):
    """复制到剪贴板"""
    try:
        subprocess.run(
            ["powershell", "-Command", f"Set-Clipboard '{text}'"],
            capture_output=True
        )
        print(f"📋 已将 \"{text}\" 复制到剪贴板")
    except Exception as e:
        print(f"⚠️ 复制失败：{e}")

def extract_invite_code(page):
    """从页面 DOM 中提取邀请码"""
    try:
        # 执行 JavaScript 提取文本
        all_text = page.evaluate("() => document.body.innerText")
        lines = [line.strip() for line in all_text.split('\n') if line.strip()]
        
        # 查找"当前邀请码"行
        current_invite_index = -1
        for i, line in enumerate(lines):
            # 跳过"当前邀请码已用完"
            if '当前邀请码' in line and '已用完' in line:
                continue
            
            # 找到"当前邀请码"单独成行
            if line == '当前邀请码':
                current_invite_index = i
                break
        
        # 如果找到了"当前邀请码"，检查下一行
        if current_invite_index >= 0 and current_invite_index < len(lines) - 1:
            next_line = lines[current_invite_index + 1]
            
            # 验证：必须是 5 位中文字符
            import re
            if re.match(r'^[\u4e00-\u9fa5]{5}$', next_line):
                return next_line
        
        return None
    except Exception as e:
        print(f"⚠️ 提取失败：{e}")
        return None

def get_invite_code():
    """访问悟空官网并获取邀请码"""
    config = load_config()
    timeout_minutes = config["wukong"]["invite_code_timeout_minutes"]
    timeout_seconds = timeout_minutes * 60
    
    print("🎯 开始获取悟空邀请码...")
    print("")
    
    # 清空剪贴板
    clear_clipboard()
    print("")
    
    start_time = time.time()
    attempt = 0
    
    with sync_playwright() as p:
        # 启动浏览器（无头模式）
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # 首次访问官网
            print("🌐 正在访问悟空官网...")
            page.goto(
                "https://wukong.dingtalk.com/?from=wukong_yqm_guide",
                wait_until="networkidle",
                timeout=30000
            )
            
            # 等待页面加载
            print("⏳ 等待页面加载...")
            time.sleep(3)
            
            while True:
                attempt += 1
                
                # 检查是否超时
                elapsed = time.time() - start_time
                if elapsed > timeout_seconds:
                    print(f"\n⏰ 已超过 {timeout_minutes} 分钟，停止获取")
                    print(f"💡 共尝试 {attempt} 次")
                    print("💡 请在下一个整点前 1-2 分钟再试")
                    
                    # 语音播报
                    speak_notification("很遗憾，未成功获取邀请码")
                    return None
                
                try:
                    print(f"\n🔄 第 {attempt} 次尝试...")
                    
                    # 刷新页面（立即循环，不重新启动浏览器）
                    page.reload(wait_until="networkidle", timeout=30000)
                    
                    # 短暂等待页面渲染
                    time.sleep(1)
                    
                    # 滚动页面，触发懒加载
                    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    time.sleep(0.5)
                    page.evaluate("window.scrollTo(0, 0)")
                    time.sleep(0.5)
                    
                    # 提取邀请码
                    print("🔍 正在从 DOM 中提取邀请码...")
                    invite_code = extract_invite_code(page)
                    
                    if invite_code:
                        print(f"✅ 成功提取邀请码：{invite_code}")
                        print(f"\n✅ 成功获取邀请码：{invite_code}")
                        print(f"📊 共尝试 {attempt} 次")
                        
                        # 先复制到剪贴板（确保用户可以立即粘贴）
                        if config["notification"]["copy_to_clipboard"]:
                            copy_to_clipboard(invite_code)
                            print("\n📋 已复制到剪贴板")
                        
                        # 再语音播报（用户听到后可以直接去粘贴）
                        speak_notification("恭喜您，已成功获取邀请码")
                        
                        print("\n✨ 完成！请立即在悟空APP中按 Ctrl+V 粘贴")
                        return invite_code
                    
                    else:
                        print("⚠️ 未找到有效邀请码，立即重试...")
                        
                except Exception as e:
                    print(f"⚠️ 单次获取失败：{e}")
                    continue
                
        finally:
            browser.close()

if __name__ == "__main__":
    try:
        result = get_invite_code()
        if result:
            sys.exit(0)
        else:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 程序异常：{e}")
        sys.exit(1)
