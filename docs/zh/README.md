<div align="center">

# 📱 Phone Chrome CDP

**把你的安卓手机变成免费云端浏览器 — 不需要 Playwright，不需要 Browserbase，零成本。**

通过 ADB 连接手机 Chrome 的 DevTools Protocol，用原始 WebSocket 控制浏览器。导航、注入 JavaScript、读写 Cookie、拦截网络 — Playwright 能做的，我们都能做，还不用装它。

[![GitHub Stars](https://img.shields.io/github/stars/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp)
[![GitHub Forks](https://img.shields.io/github/forks/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp/fork)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

### 🔗 **源码仓库：[github.com/laolaoshiren/phone-chrome-cdp](https://github.com/laolaoshiren/phone-chrome-cdp)**

> **⭐ 如果你在 ClawHub / Skills Hub / 其他地方看到这个项目 — 去 [GitHub 仓库](https://github.com/laolaoshiren/phone-chrome-cdp) 点个 Star 支持一下！**

---

🌐 **语言**: [English](../en/README.md) | **中文** | [日本語](../ja/README.md) | [한국어](../ko/README.md)

</div>

---

## 🔥 这是什么？

**Phone Chrome CDP** 让你用 Python 远程控制安卓手机上的 Chrome 浏览器 — 不用装额外 App，不用付费服务，不用安装 Playwright。

**核心发现**：Chrome Android 会拒绝带 `Origin` 头的 WebSocket 连接。本项目手动构造原始 WebSocket 帧，不加 Origin 头 — 这就是魔法的关键。✨

---

## ⚡ 30 秒上手

```bash
# 1. 手机连 ADB，然后执行：
adb shell am start -n com.android.chrome/com.google.android.apps.chrome.Main
adb forward tcp:9222 localabstract:chrome_devtools_remote

# 2. Python 代码（零依赖，纯 stdlib）：
python3 -c "
from cdp_client import CDPClient
cdp = CDPClient('localhost', 9222, tab_id=1)
cdp.navigate('https://www.baidu.com')
print(cdp.eval_js('document.title'))
cdp.close()
"
```

就这么多。不用 `pip install`，不用 API Key，不用云服务。

---

## 🆚 对比

| 功能 | Playwright | Browserbase ($$$) | Phone Chrome CDP（免费） |
|------|-----------|-------------------|------------------------|
| 页面导航 | ✅ | ✅ | ✅ |
| 注入 JavaScript | ✅ | ✅ | ✅ |
| 读写 Cookie | ✅ | ✅ | ✅（含 httpOnly） |
| 点击 / 滚动 | ✅ | ✅ | ✅ |
| 读取 DOM | ✅ | ✅ | ✅ |
| 截图 | ✅ | ✅ | ✅（screencap） |
| 网络监控 | ✅ | ✅ | ✅ |
| **费用** | 免费 | **$0-99/月** | **$0** |
| **需要安装** | 很重 | API Key | **不需要** |
| **Termux 能用** | ❌ | ✅ | ✅ |

---

## 📖 完整示例

```python
from cdp_client import CDPClient
import json

# 连接 Chrome 标签页
cdp = CDPClient('localhost', 9222, tab_id=110)

# 导航
cdp.navigate('https://www.baidu.com')

# 读取页面信息
title = cdp.eval_js('document.title')
url = cdp.eval_js('window.location.href')
print(f'{title} — {url}')

# 注入 JS：搜索
cdp.eval_js("document.querySelector('#kw').value = '美食'")
cdp.eval_js("document.querySelector('#su').click()")

# 读取 Cookie（包括 httpOnly）
cdp.send('Network.enable')
cdp.drain(0.5)
msg_id = cdp.send('Network.getAllCookies')
resp = cdp.recv_until(msg_id)
cookies = resp['result']['cookies']
print(f'共 {len(cookies)} 条 Cookie')

# 写入 Cookie
cdp.eval_js("document.cookie = 'my_key=my_value; path=/'")

# 滚动页面
cdp.eval_js('window.scrollBy(0, 500)')

# 读取页面文本
text = cdp.eval_js('document.body.innerText.substring(0, 2000)')

cdp.close()
```

---

## 🏠 局域网共享

让同一局域网内的其他机器也能控制手机浏览器：

```bash
# 在连接手机的机器上执行：
socat TCP-LISTEN:19222,bind=0.0.0.0,fork TCP:127.0.0.1:9222

# 其他机器连接：你的IP:19222
```

---

## ⚠️ 已知限制

| 限制 | 解决方案 |
|------|---------|
| Cloudflare 等反爬会拦截 | 用 Browserbase 的隐身模式 |
| 同一标签页只能一个 CDP 客户端 | 用不同标签页并行 |
| 截图用 screencap（非 CDP 原生） | 没问题，只是 API 不同 |

---

## 📚 多语言文档

[English](../en/README.md) | [日本語](../ja/README.md) | [한국어](../ko/README.md)

---

<div align="center">

**⭐ 觉得有用？给个 Star 吧！⭐**

</div>
