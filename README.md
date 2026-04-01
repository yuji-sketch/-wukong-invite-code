# 悟空邀请码获取工具

自动获取悟空 APP 邀请码并复制到剪贴板，支持语音播报和超时控制。

## 🌟 功能特性

- 🚀 **立即循环**：高频轮询，7分钟可尝试 100+ 次
- 📋 **自动复制**：获取成功后自动复制到剪贴板
- 🔊 **语音播报**：中文语音提示，无需看屏幕
- ⏰ **超时保护**：7分钟后自动结束
- 🖥️ **后台运行**：无头模式，无弹窗干扰

## 📦 安装

### 作为 OpenClaw Skill 安装

```bash
npx skills add YOUR_GITHUB_USERNAME/wukong-invite-code -g -y
```

### 独立使用

1. 克隆仓库
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/wukong-invite-code.git
cd wukong-invite-code
```

2. 安装依赖
```bash
pip install playwright
playwright install chromium
```

3. 运行
```bash
python get_wukong_code_quick.py
```

或双击 `start-python.bat`（Windows）

## 🎯 使用方法

### 在 OpenClaw/Qoder 中使用

直接说：
- "获取悟空邀请码"
- "帮我抢悟空邀请码"
- "悟空邀请码"

### 独立运行

```bash
python get_wukong_code_quick.py
```

### 使用步骤

1. **启动脚本**：运行命令或双击 bat 文件
2. **等待结果**：听到语音播报
3. **粘贴使用**：获取成功后，直接在悟空 APP 中 **Ctrl+V** 粘贴

> 💡 **提示**：邀请码已自动复制到剪贴板，无需手动复制！

## ⏰ 最佳使用时机

整点前 1-2 分钟开始成功率最高：

| 时段 | 推荐时间 |
|------|---------|
| 上午 | 8:58, 9:58, 10:58 |
| 下午 | 13:58, 14:58, 15:58 |
| 晚上 | 19:58, 20:58 |

## 📁 文件说明

- `SKILL.md` - OpenClaw Skill 定义文件
- `get_wukong_code_quick.py` - Python 主程序
- `start-python.bat` - Windows 启动脚本
- `config.json` - 配置文件
- `LICENSE` - MIT 许可证

## 🔧 系统要求

- Python 3.8+
- Windows/macOS/Linux
- 网络连接

## 📝 依赖

- `playwright` - 浏览器自动化

## ⚠️ 注意事项

- 确保网络畅通
- 整点前开始成功率最高
- 7分钟后自动结束
- 首次使用需要安装依赖

## 🤝 贡献

欢迎提交 Issue 和 PR！

## 📄 许可证

MIT License

---

如果这个项目对你有帮助，请给个 ⭐ Star！
