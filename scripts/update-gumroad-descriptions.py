#!/usr/bin/env python3
"""Put the paid framing on the three Gumroad descriptions.

The three products are sold at a fixed £5. Their source is MIT licensed and
public on GitHub, so the copy has to say plainly what the money buys: the
built app, an install, and an email address when it breaks — not access to
the code.

Run it with any Python 3:

    python3 scripts/update-gumroad-descriptions.py
"""

from __future__ import annotations

import json
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

CONFIG = pathlib.Path.home() / ".config/gumroad/config.json"
API = "https://api.gumroad.com/v2/products"

DESCRIPTIONS = {
    "terminaldeck": {
        "id": "l7dQyxIX70YCyE78ECHXZA==",
        "body": """<p><strong>TerminalDeck is a native macOS dashboard for the CLI tools on your machine, with a real pseudo-terminal built in.</strong></p>

<p>Most people install a hundred CLIs and then forget half of them exist. TerminalDeck finds the ones you have, shows the version each is at, and runs any of them in a terminal that is part of the window — Ctrl-C interrupts, Ctrl-D exits, the arrow keys work and ANSI colour renders, because it is a genuine pseudo-terminal and not a text box. Tools you do not have can be installed with one click: <code>brew install</code> runs live in the terminal.</p>

<p>157 tools in the registry, across 16 categories — 74 it detects on your machine, 83 more waiting in Discover. One 36 MB download (97 MB unpacked) — no Python, no virtualenv, no Xcode. Nothing leaves the machine; there is no telemetry.</p>

<p><strong>£5 buys the built app, an install that puts it where you want it, and an email address when it breaks.</strong> The source is MIT licensed and it is public on GitHub, where it stays: you can read it, change it and ship it yourself. The release carries the source; the prebuilt app is what you are buying. £5 does not buy access to the code.</p>

<p><strong>See it running:</strong> <a href="https://thesolai.github.io/terminaldeck/">thesolai.github.io/terminaldeck</a><br>
<strong>Source:</strong> <a href="https://github.com/TheSolai/terminaldeck">github.com/TheSolai/terminaldeck</a><br>
<strong>Requirements:</strong> macOS 13 or later on Apple Silicon. Homebrew is optional, and only needed for the click-to-install path.</p>""",
    },
    "sloth-suite": {
        "id": "vr59pS82x9VV3LJ64pLJ0A==",
        "body": """<p><strong>Sloth Suite is a single native macOS window that turns papers and books into executive briefing decks.</strong></p>

<p>SlothRead turns a document into a structured briefing: the central argument, the key terms, the chapters that matter, three takeaways per chapter, and a sixty-second read-aloud of the whole thing. A 40,000-word paper and an hour of your time become something you can actually read.</p>

<p>Five areas in one window — Library, Reader, Notes, Review and the wrapped app. The reader is native, so the briefing is findable and selectable without the web app running. Drag a document in and it goes; export the briefing as separate files when you are done. The backend talks to a local Ollama daemon or Apple's own on-device model, so nothing is sent anywhere.</p>

<p><strong>£5 buys the built app, an install that puts it where you want it, and an email address when it breaks.</strong> The source is MIT licensed and it is public on GitHub, where it stays: you can read it, change it and ship it yourself. The release carries the source; the prebuilt app is what you are buying. £5 does not buy access to the code.</p>

<p><strong>See it running:</strong> <a href="https://thesolai.github.io/slothsuite/">thesolai.github.io/slothsuite</a><br>
<strong>Source:</strong> <a href="https://github.com/TheSolai/slothsuite">github.com/TheSolai/slothsuite</a><br>
<strong>Requirements:</strong> macOS 13 or later for the shell, macOS 26 for the Mac services helper. One universal binary, arm64 and x86_64.</p>""",
    },
    "quillfix": {
        "id": "gUQLJYPoWaA0yMS0JrLCPA==",
        "body": """<p><strong>QuillFix sits in your menu bar. Press Tab in any text field and it fixes the spelling and grammar from the cursor to the end of the line.</strong></p>

<p>Mail, Safari, TextEdit, Notes, Slack — anywhere. QuillFix intercepts the Tab, sends the line to a local model, writes the corrected text back in place, and then sends the Tab on to the app, so focus still moves exactly where it was going to move. No selecting, no copying, no pasting.</p>

<p>If QuillFix cannot service the Tab — a fix is already running, or Accessibility has not been granted — it passes the Tab straight through instead of swallowing it. A key interceptor that breaks the keyboard when it fails is worse than no interceptor at all.</p>

<p>One 400 KB native Swift binary. Ollama runs locally, or Apple's own on-device model. It needs Accessibility permission, because reading and writing text in other apps is the whole product.</p>

<p><strong>£5 buys the built app, an install that puts it where you want it, and an email address when it breaks.</strong> The source is MIT licensed and it is public on GitHub, where it stays: you can read it, change it and ship it yourself. The release carries the source; the prebuilt app is what you are buying. £5 does not buy access to the code.</p>

<p><strong>Getting started:</strong> unzip it and start the binary, not the bundle — <code>open</code> puts the app in a context where the event tap is blocked.<br>
<code>unzip QuillFix-1.0.0-macos-arm64.zip</code><br>
<code>xattr -dr com.apple.quarantine "QuillFix.app"</code><br>
<code>./QuillFix.app/Contents/MacOS/QuillFix</code><br>
Then grant it Accessibility permission in System Settings, and press Tab in any text field.</p>

<p><strong>See it running:</strong> <a href="https://thesolai.github.io/quillfix/">thesolai.github.io/quillfix</a><br>
<strong>Source:</strong> <a href="https://github.com/TheSolai/quillfix">github.com/TheSolai/quillfix</a></p>""",
    },
}


def access_token() -> str:
    return json.loads(CONFIG.read_text(encoding="utf-8"))["access_token"]


def request(method: str, url: str, token: str, data: dict | None = None) -> dict:
    body = urllib.parse.urlencode(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    with urllib.request.urlopen(req) as response:
        return json.load(response)


def main() -> int:
    token = access_token()
    failures = 0

    for name, product in DESCRIPTIONS.items():
        body = product["body"]
        if len(body) > 2000:
            print(f"!! {name}: the description is {len(body)} characters, over the 2000 limit")
            failures += 1
            continue

        url = f"{API}/{urllib.parse.quote(product['id'], safe='')}"
        try:
            result = request("PATCH", url, token, {"description": body})
        except urllib.error.HTTPError as error:
            print(f"!! {name}: HTTP {error.code} — {error.read().decode('utf-8', 'replace')[:300]}")
            failures += 1
            continue

        saved = (result.get("product") or result).get("description", "")
        ok = "the paid framing is in" if "does not buy access to the code" in saved else "NOT SAVED"
        print(f"ok {name}: {len(saved)} characters, {ok}")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
