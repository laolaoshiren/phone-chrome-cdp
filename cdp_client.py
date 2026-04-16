"""
Phone Chrome CDP — Control Android Chrome via ADB + raw WebSocket.

Zero dependencies. Pure Python stdlib.
The key trick: Chrome Android rejects WebSocket with Origin header,
so we manually construct raw frames without one.

Usage:
    from cdp_client import CDPClient

    cdp = CDPClient('localhost', 9222, tab_id=110)
    cdp.navigate('https://www.google.com')
    title = cdp.eval_js('document.title')
    cdp.close()

GitHub: https://github.com/laolaoshiren/phone-chrome-cdp
"""

import socket
import base64
import os
import struct
import json
import time
import urllib.request


class CDPClient:
    """Raw WebSocket Chrome DevTools Protocol client.

    Connects to Chrome's DevTools via ADB port forwarding.
    Works on Android Chrome where normal WebSocket libraries fail
    due to Origin header restrictions.
    """

    def __init__(self, host="localhost", port=9222, tab_id=None, ws_url=None):
        """Connect to a Chrome tab.

        Args:
            host: ADB-forwarded host (default: localhost)
            port: ADB-forwarded port (default: 9222)
            tab_id: Chrome tab ID (from /json/list)
            ws_url: Full WebSocket URL (alternative to tab_id)

        Setup:
            adb shell am start -n com.android.chrome/com.google.android.apps.chrome.Main
            adb forward tcp:9222 localabstract:chrome_devtools_remote
        """
        if ws_url:
            path = ws_url.replace(f"ws://{host}:{port}", "")
        elif tab_id is not None:
            path = f"/devtools/page/{tab_id}"
        else:
            raise ValueError("Provide either tab_id or ws_url")

        self.sock = socket.create_connection((host, port), timeout=10)
        key = base64.b64encode(os.urandom(16)).decode()

        # Raw HTTP upgrade — NO Origin header (that's the trick!)
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n"
            f"\r\n"
        )
        self.sock.sendall(req.encode())

        # Read upgrade response
        resp = b""
        while b"\r\n\r\n" not in resp:
            resp += self.sock.recv(4096)

        if b"101" not in resp.split(b"\r\n")[0]:
            raise ConnectionError(f"WebSocket upgrade failed: {resp[:200]}")

        self._msg_id = 0

    def send(self, method, params=None):
        """Send a CDP command.

        Args:
            method: CDP method name (e.g., 'Page.navigate')
            params: Optional parameters dict

        Returns:
            Message ID for matching responses
        """
        self._msg_id += 1
        cmd = {"id": self._msg_id, "method": method}
        if params:
            cmd["params"] = params

        data = json.dumps(cmd).encode()
        mask = os.urandom(4)
        frame = bytearray([0x81])  # FIN + text opcode

        length = len(data)
        if length < 126:
            frame.append(0x80 | length)
        elif length < 65536:
            frame.append(0x80 | 126)
            frame.extend(struct.pack(">H", length))
        else:
            frame.append(0x80 | 127)
            frame.extend(struct.pack(">Q", length))

        frame.extend(mask)
        frame.extend(b ^ mask[i % 4] for i, b in enumerate(data))
        self.sock.sendall(bytes(frame))

        return self._msg_id

    def recv_raw(self, timeout=5):
        """Receive a single WebSocket frame.

        Args:
            timeout: Socket timeout in seconds

        Returns:
            Parsed JSON dict, or None on close
        """
        self.sock.settimeout(timeout)
        header = self.sock.recv(2)
        if len(header) < 2:
            return None

        opcode = header[0] & 0x0F
        length = header[1] & 0x7F

        if length == 126:
            length = struct.unpack(">H", self.sock.recv(2))[0]
        elif length == 127:
            length = struct.unpack(">Q", self.sock.recv(8))[0]

        masked = header[1] & 0x80
        if masked:
            mask_key = self.sock.recv(4)

        data = bytearray()
        while len(data) < length:
            chunk = self.sock.recv(length - len(data))
            if not chunk:
                break
            data.extend(chunk)

        if masked:
            data = bytearray(b ^ mask_key[i % 4] for i, b in enumerate(data))

        if opcode == 0x8:  # close
            return None

        return json.loads(data.decode())

    def recv_until(self, target_id, timeout=10):
        """Receive until we get a response for the target message ID.

        Args:
            target_id: Message ID to wait for
            timeout: Max wait time in seconds

        Returns:
            Response dict, or None on timeout
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            try:
                msg = self.recv_raw(timeout=max(0.1, deadline - time.time()))
                if msg and msg.get("id") == target_id:
                    return msg
            except socket.timeout:
                continue
        return None

    def drain(self, timeout=1):
        """Drain pending events from the queue.

        Args:
            timeout: Time to wait for events
        """
        deadline = time.time() + timeout
        while time.time() < deadline:
            self.sock.settimeout(0.1)
            try:
                self.sock.recv(4096)
            except (socket.timeout, Exception):
                pass

    def eval_js(self, expression, timeout=10):
        """Execute JavaScript and return the result value.

        Args:
            expression: JavaScript code to execute
            timeout: Max wait time

        Returns:
            The value returned by the JS expression
        """
        msg_id = self.send("Runtime.evaluate", {
            "expression": expression,
            "returnByValue": True
        })
        resp = self.recv_until(msg_id, timeout)
        if resp and "result" in resp:
            result = resp["result"].get("result", {})
            if result.get("type") == "undefined":
                return None
            return result.get("value")
        return None

    def navigate(self, url):
        """Navigate to a URL.

        Args:
            url: Target URL
        """
        self.send("Page.navigate", {"url": url})
        time.sleep(3)

    def get_cookies(self):
        """Get all cookies including httpOnly.

        Returns:
            List of cookie dicts
        """
        self.send("Network.enable")
        self.drain(0.5)
        msg_id = self.send("Network.getAllCookies")
        resp = self.recv_until(msg_id)
        if resp and "result" in resp:
            return resp["result"].get("cookies", [])
        return []

    def get_tabs(host="localhost", port=9222):
        """Static: Get list of open Chrome tabs.

        Args:
            host: ADB-forwarded host
            port: ADB-forwarded port

        Returns:
            List of tab dicts with id, title, url, webSocketDebuggerUrl
        """
        url = f"http://{host}:{port}/json/list"
        resp = urllib.request.urlopen(url, timeout=5)
        return json.loads(resp.read())

    def screenshot(output_path="screenshot.png"):
        """Static: Take a screenshot via ADB screencap.

        Args:
            output_path: Where to save the PNG
        """
        import subprocess
        subprocess.run("adb shell screencap -p /sdcard/screen.png", shell=True, check=True)
        subprocess.run(f"adb pull /sdcard/screen.png {output_path}", shell=True, check=True)

    def close(self):
        """Close the WebSocket connection."""
        try:
            # Send close frame
            self.sock.sendall(bytes([0x88, 0x00]))
        except:
            pass
        self.sock.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


# Convenience: setup helper
def setup_chrome():
    """Start Chrome and forward CDP port. Run once before using CDPClient."""
    import subprocess
    subprocess.run(
        "adb shell am start -n com.android.chrome/com.google.android.apps.chrome.Main",
        shell=True
    )
    time.sleep(3)
    subprocess.run("adb forward --remove tcp:9222 2>/dev/null", shell=True)
    subprocess.run(
        "adb forward tcp:9222 localabstract:chrome_devtools_remote",
        shell=True
    )
    print("✅ Chrome ready. CDP at localhost:9222")


if __name__ == "__main__":
    print("📱 Phone Chrome CDP")
    print("=" * 40)

    setup_chrome()
    time.sleep(1)

    tabs = CDPClient.get_tabs()
    print(f"\n📋 Open tabs ({len(tabs)}):")
    for t in tabs[:5]:
        print(f"  [{t['id']}] {t.get('title', '?')[:50]}")

    if tabs:
        tab_id = tabs[0]["id"]
        print(f"\n🔗 Connecting to tab {tab_id}...")
        with CDPClient(tab_id=tab_id) as cdp:
            title = cdp.eval_js("document.title")
            url = cdp.eval_js("window.location.href")
            print(f"📄 Title: {title}")
            print(f"📄 URL: {url}")
            print("\n✅ All good!")
