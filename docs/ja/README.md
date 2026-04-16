<div align="center">

# 📱 Phone Chrome CDP

**Android スマートフォンを無料のクラウドブラウザに — Playwright不要、Browserbase不要、コストゼロ。**

ADB を使ってスマホの Chrome を raw WebSocket CDP で制御。ナビゲート、JavaScript注入、Cookie読み書き、ネットワーク監視 — Playwrightでできることを、インストールなしで実現。

[![GitHub Stars](https://img.shields.io/github/stars/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp)
[![GitHub Forks](https://img.shields.io/github/forks/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp/fork)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

### 🔗 **ソースコード: [github.com/laolaoshiren/phone-chrome-cdp](https://github.com/laolaoshiren/phone-chrome-cdp)**

> **⭐ ClawHub / Skills Hub で見つけたら、[GitHub リポジトリ](https://github.com/laolaoshiren/phone-chrome-cdp)に Star を！**

---

🌐 **言語**: [English](../en/README.md) | [中文](../zh/README.md) | **日本語** | [한국어](../ko/README.md)

</div>

---

## 🔥 これは何？

**Phone Chrome CDP** は Python を使って Android スマートの Chrome ブラウザをリモート制御するライブラリです。追加アプリ不要、有料サービス不要、Playwright のインストール不要。

**重要な発見**: Chrome Android は `Origin` ヘッダー付きの WebSocket 接続を拒否します。このライブラリは Origin なしで生の WebSocket フレームを手動構築 — それが魔法のワザです。✨

---

## ⚡ 30秒で始める

```bash
# 1. スマートフォンを ADB で接続：
adb shell am start -n com.android.chrome/com.google.android.apps.chrome.Main
adb forward tcp:9222 localabstract:chrome_devtools_remote

# 2. Python で使用（依存ゼロ、標準ライブラリのみ）：
python3 -c "
from cdp_client import CDPClient
cdp = CDPClient('localhost', 9222, tab_id=1)
cdp.navigate('https://www.google.com')
print(cdp.eval_js('document.title'))
cdp.close()
"
```

これだけ。`pip install` 不要。APIキー不要。クラウドサービス不要。

---

## 🆚 比較

| 機能 | Playwright | Browserbase（有料） | Phone Chrome CDP（無料） |
|------|-----------|-------------------|------------------------|
| ページ遷移 | ✅ | ✅ | ✅ |
| JavaScript注入 | ✅ | ✅ | ✅ |
| Cookie読み書き | ✅ | ✅ | ✅（httpOnly含む） |
| クリック/スクロール | ✅ | ✅ | ✅ |
| DOM読み取り | ✅ | ✅ | ✅ |
| スクリーンショット | ✅ | ✅ | ✅（screencap） |
| ネットワーク監視 | ✅ | ✅ | ✅ |
| **費用** | 無料 | **$0-99/月** | **$0** |
| **インストール** | 重い | APIキー | **不要** |
| **Termux対応** | ❌ | ✅ | ✅ |

---

## 📚 他の言語

[English](../en/README.md) | [中文](../zh/README.md) | [한국어](../ko/README.md)

---

<div align="center">

**⭐ 役に立ったら Star をお願いします！⭐**

</div>
