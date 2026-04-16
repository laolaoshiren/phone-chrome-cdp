<div align="center">

# 📱 Phone Chrome CDP

**Turn your Android phone into a free cloud browser — no Playwright, no Browserbase, zero cost.**

Control Chrome on your phone via ADB using raw WebSocket CDP. Navigate, inject JavaScript, read/write cookies, intercept network — everything Playwright can do, without installing it.

[![GitHub Stars](https://img.shields.io/github/stars/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp)
[![GitHub Forks](https://img.shields.io/github/forks/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp/fork)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Android%20%2B%20ADB-green.svg)]()
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-brightgreen.svg)]()

### 🔗 **Source Code: [github.com/laolaoshiren/phone-chrome-cdp](https://github.com/laolaoshiren/phone-chrome-cdp)**

> **⭐ If you found this on ClawHub / Skills Hub / elsewhere — Star the [GitHub repo](https://github.com/laolaoshiren/phone-chrome-cdp) for updates!**

---

🌐 **Language**: [English](docs/en/README.md) | [中文](docs/zh/README.md) | [日本語](docs/ja/README.md) | [한국어](docs/ko/README.md)

</div>

---

## 🚀 What Is This?

**Phone Chrome CDP** lets you control your Android phone's Chrome browser remotely using Python — no extra apps, no paid services, no Playwright installation needed.

| Feature | Playwright | Browserbase ($$$) | Phone Chrome CDP (FREE) |
|---------|-----------|-------------------|------------------------|
| Navigate pages | ✅ | ✅ | ✅ |
| Inject JavaScript | ✅ | ✅ | ✅ |
| Read/Write Cookies | ✅ | ✅ | ✅ (incl. httpOnly) |
| Click / Scroll | ✅ | ✅ | ✅ |
| Read DOM | ✅ | ✅ | ✅ |
| Screenshot | ✅ | ✅ | ✅ (via screencap) |
| Network monitoring | ✅ | ✅ | ✅ |
| **Cost** | Free | **$0-99/mo** | **$0** |
| **Install required** | Heavy | API key | **None** |
| **Works on Termux** | ❌ | ✅ | ✅ |

---

## ⚡ Quick Start (30 seconds)

```bash
# 1. Connect phone via ADB, then run:
adb shell am start -n com.android.chrome/com.google.android.apps.chrome.Main
adb forward tcp:9222 localabstract:chrome_devtools_remote

# 2. Use it in Python (zero dependencies, stdlib only):
python3 -c "
from cdp_client import CDPClient
cdp = CDPClient('localhost', 9222, tab_id=1)
cdp.navigate('https://www.google.com')
print(cdp.eval_js('document.title'))
cdp.close()
"
```

That's it. No `pip install`. No API keys. No cloud services.

---

## 🎯 Features

- 🔌 **Raw WebSocket CDP** — bypasses Chrome Android's Origin restriction
- 🧩 **Zero dependencies** — pure Python stdlib (socket, json, struct)
- 📱 **Phone = Cloud Browser** — your Android device becomes a remote-controlled browser
- 🍪 **Full Cookie access** — read all cookies including httpOnly via `Network.getAllCookies`
- 💉 **JavaScript injection** — execute any JS in the page context
- 🌐 **Network monitoring** — enable CDP Network domain for request tracking
- 📸 **Screenshot support** — via ADB screencap
- 🏠 **LAN sharing** — expose to other machines via socat

---

## 📖 Usage

```python
from cdp_client import CDPClient
import json

# Connect to Chrome tab
cdp = CDPClient('localhost', 9222, tab_id=110)

# Navigate
cdp.navigate('https://www.baidu.com')

# Read page info
title = cdp.eval_js('document.title')
url = cdp.eval_js('window.location.href')
print(f'{title} — {url}')

# Inject JS: search
cdp.eval_js("document.querySelector('#kw').value = '美食'")
cdp.eval_js("document.querySelector('#su').click()")

# Read cookies (including httpOnly)
cdp.send('Network.enable')
cdp.drain(0.5)
msg_id = cdp.send('Network.getAllCookies')
resp = cdp.recv_until(msg_id)
cookies = resp['result']['cookies']
print(f'Found {len(cookies)} cookies')

# Write cookie
cdp.eval_js("document.cookie = 'my_key=my_value; path=/'")

# Scroll
cdp.eval_js('window.scrollBy(0, 500)')

# Read page text
text = cdp.eval_js('document.body.innerText.substring(0, 2000)')

cdp.close()
```

---

## 🏗️ Architecture

```
┌─────────────┐    ADB     ┌─────────────┐  WebSocket  ┌─────────────┐
│   Python    │ ──────────▶│   Phone     │ ──────────▶│   Chrome    │
│  CDPClient  │  forward   │  (Android)  │  (no Origin)│  DevTools   │
└─────────────┘            └─────────────┘            └─────────────┘
     Your code                Your phone                 Browser
```

**Key insight**: Chrome Android rejects WebSocket connections with an `Origin` header. This library manually constructs raw WebSocket frames without Origin — that's the magic trick. ✨

---

## 🌍 LAN Sharing

Share your phone's browser with other machines on the same network:

```bash
# On the machine connected to the phone:
socat TCP-LISTEN:19222,bind=0.0.0.0,fork TCP:127.0.0.1:9222

# Other machines connect to: your_ip:19222
```

---

## 📚 Documentation

| Language | Link |
|----------|------|
| 🇺🇸 English | [docs/en/README.md](docs/en/README.md) |
| 🇨🇳 中文 | [docs/zh/README.md](docs/zh/README.md) |
| 🇯🇵 日本語 | [docs/ja/README.md](docs/ja/README.md) |
| 🇰🇷 한국어 | [docs/ko/README.md](docs/ko/README.md) |

---

## ⚠️ Limitations

| Limitation | Workaround |
|-----------|------------|
| Cloudflare / anti-bot blocking | Use Browserbase for stealth mode |
| Only one CDP client per tab | Use different tabs for parallel work |
| Screenshot via screencap (not CDP native) | Works fine, just different API |

---

## 🤝 Contributing

Contributions welcome! Please open an issue or submit a PR.

## 📄 License

MIT License — do whatever you want with it.

---

<div align="center">

**⭐ If this helped you, give it a star! ⭐**

[![Star History Chart](https://api.star-history.com/svg?repos=laolaoshiren/phone-chrome-cdp&type=Date)](https://star-history.com/#laolaoshiren/phone-chrome-cdp&Date)

</div>
