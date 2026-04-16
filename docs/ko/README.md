<div align="center">

# 📱 Phone Chrome CDP

**안드로이드 스마트폰을 무료 클라우드 브라우저로 — Playwright 불필요, Browserbase 불필요, 비용 제로.**

ADB를 통해 스마트폰의 Chrome을 raw WebSocket CDP로 제어. 탐색, JavaScript 주입, Cookie 읽기/쓰기, 네트워크 모니터링 — Playwright가 할 수 있는 모든 것을 설치 없이 구현.

[![GitHub Stars](https://img.shields.io/github/stars/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp)
[![GitHub Forks](https://img.shields.io/github/forks/laolaoshiren/phone-chrome-cdp?style=social)](https://github.com/laolaoshiren/phone-chrome-cdp/fork)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

### 🔗 **소스 코드: [github.com/laolaoshiren/phone-chrome-cdp](https://github.com/laolaoshiren/phone-chrome-cdp)**

> **⭐ ClawHub / Skills Hub에서 발견하셨다면 [GitHub 저장소](https://github.com/laolaoshiren/phone-chrome-cdp)에 Star를 눌러주세요!**

---

🌐 **언어**: [English](../en/README.md) | [中文](../zh/README.md) | [日本語](../ja/README.md) | **한국어**

</div>

---

## 🔥 이게 뭔가요?

**Phone Chrome CDP**는 Python을 사용하여 안드로이드 스마트폰의 Chrome 브라우ザ를 원격 제어하는 라이브러리입니다. 추가 앱 불필요, 유료 서비스 불필요, Playwright 설치 불필요.

**핵심 발견**: Chrome Android는 `Origin` 헤더가 있는 WebSocket 연결을 거부합니다. 이 라이브러리는 Origin 없이 raw WebSocket 프레임을 수동으로 구성 — 이게 마법의 비결입니다.✨

---

## ⚡ 30초 만에 시작하기

```bash
# 1. 스마트폰을 ADB로 연결:
adb shell am start -n com.android.chrome/com.google.android.apps.chrome.Main
adb forward tcp:9222 localabstract:chrome_devtools_remote

# 2. Python으로 사용 (의존성 제로, 표준 라이브러리만):
python3 -c "
from cdp_client import CDPClient
cdp = CDPClient('localhost', 9222, tab_id=1)
cdp.navigate('https://www.google.com')
print(cdp.eval_js('document.title'))
cdp.close()
"
```

이것이 전부. `pip install` 불필요. API 키 불필요. 클라우드 서비스 불필요.

---

## 🆚 비교

| 기능 | Playwright | Browserbase (유료) | Phone Chrome CDP (무료) |
|------|-----------|-------------------|------------------------|
| 페이지 탐색 | ✅ | ✅ | ✅ |
| JavaScript 주입 | ✅ | ✅ | ✅ |
| Cookie 읽기/쓰기 | ✅ | ✅ | ✅ (httpOnly 포함) |
| 클릭 / 스크롤 | ✅ | ✅ | ✅ |
| DOM 읽기 | ✅ | ✅ | ✅ |
| 스크린샷 | ✅ | ✅ | ✅ (screencap) |
| 네트워크 모니터링 | ✅ | ✅ | ✅ |
| **비용** | 무료 | **$0-99/월** | **$0** |
| **설치 필요** | 무거움 | API 키 | **불필요** |
| **Termux 지원** | ❌ | ✅ | ✅ |

---

## 📚 다른 언어

[English](../en/README.md) | [中文](../zh/README.md) | [日本語](../ja/README.md)

---

<div align="center">

**⭐ 도움이 되셨다면 Star를 눌러주세요!⭐**

</div>
