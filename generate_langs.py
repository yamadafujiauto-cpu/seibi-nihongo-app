# -*- coding: utf-8 -*-
"""母国語ごとの公開用フォルダを生成する（app.js等は共通、index.htmlで言語を指定）。"""
import os, shutil, json

BASE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(BASE)

LANGS = [
    {"code": "si", "repo": "seibi-nihongo-lk", "html": "si",
     "badge": "සිංහල", "name": "සෙයිබි නිහොන්ගෝ (整備日本語)"},
    {"code": "ne", "repo": "seibi-nihongo-np", "html": "ne",
     "badge": "नेपाली", "name": "सेइबि निहोन्गो (整備日本語)"},
    {"code": "my", "repo": "seibi-nihongo-mm", "html": "my",
     "badge": "မြန်မာ", "name": "セイビ 日本語 (整備日本語)"},
]

COPY = ["app.js", "styles.css", "sw.js", "icon.svg"]

INDEX = """<!DOCTYPE html>
<html lang="{html}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="robots" content="noindex, nofollow" />
  <meta name="theme-color" content="#1d6fb8" />
  <title>せいび にほんご ({badge})</title>
  <link rel="manifest" href="manifest.json" />
  <link rel="apple-touch-icon" href="icon.svg" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="default" />
  <link rel="stylesheet" href="styles.css" />
  <script>window.SEIBI_LANG = '{code}';</script>
</head>
<body>
  <header class="app-header">
    <button id="backBtn" class="back-btn" aria-label="戻る" hidden>‹</button>
    <h1 id="appTitle">せいび にほんご</h1>
    <span class="lang-badge">{badge}</span>
    <button id="romajiBtn" class="toggle-btn" title="ローマ字 ON/OFF">A</button>
  </header>
  <main id="view" class="view"></main>
  <div id="toast" class="toast" hidden></div>
  <script src="app.js"></script>
</body>
</html>
"""

MANIFEST = {
    "short_name": "せいび日本語",
    "description": "自動車・トラック整備士のための日本語自習アプリ",
    "start_url": "./", "scope": "./", "display": "standalone",
    "background_color": "#eef2f6", "theme_color": "#1d6fb8",
    "icons": [{"src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any maskable"}],
}

def main():
    for L in LANGS:
        dst = os.path.join(PARENT, L["repo"])
        os.makedirs(os.path.join(dst, "data"), exist_ok=True)
        for f in COPY:
            shutil.copy2(os.path.join(BASE, f), os.path.join(dst, f))
        shutil.copy2(os.path.join(BASE, "data", "content.json"), os.path.join(dst, "data", "content.json"))
        with open(os.path.join(dst, "index.html"), "w", encoding="utf-8") as fp:
            fp.write(INDEX.format(**L))
        man = dict(MANIFEST); man["name"] = L["name"]; man["lang"] = L["html"]
        with open(os.path.join(dst, "manifest.json"), "w", encoding="utf-8") as fp:
            json.dump(man, fp, ensure_ascii=False, indent=2)
        print("generated:", dst)

if __name__ == "__main__":
    main()
