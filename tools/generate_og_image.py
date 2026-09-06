#!/usr/bin/env python3
"""Generate the Phase 10 Open Graph image (spec §54, 1200 × 630).

Deterministic, repo-managed one-time build tool — NOT a runtime dependency:
the committed static/images/og-image.png is what the site serves.

Approach: render a plain HTML composition (site colours + the site's own
self-hosted IBM Plex Sans / JetBrains Mono woff2 files, loaded from
static/fonts via file:// URLs — no network, no CDN) and capture it with a
local headless Chromium at exactly 1200 × 630.

Usage:  python3 tools/generate_og_image.py [chromium-binary]
"""

import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FONTS = REPO / "static" / "fonts"
OUTPUT = REPO / "static" / "images" / "og-image.png"
WIDTH, HEIGHT = 1200, 630

# Site palette (Phase 2 design system) and approved §54 text content only.
HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<style>
  @font-face {{
    font-family: "IBM Plex Sans";
    src: url("file://{fonts}/ibm-plex-sans-latin-400-normal.woff2") format("woff2");
    font-weight: 400;
  }}
  @font-face {{
    font-family: "IBM Plex Sans";
    src: url("file://{fonts}/ibm-plex-sans-latin-500-normal.woff2") format("woff2");
    font-weight: 500;
  }}
  @font-face {{
    font-family: "IBM Plex Sans";
    src: url("file://{fonts}/ibm-plex-sans-latin-600-normal.woff2") format("woff2");
    font-weight: 600;
  }}
  @font-face {{
    font-family: "JetBrains Mono";
    src: url("file://{fonts}/jetbrains-mono-latin-400-normal.woff2") format("woff2");
    font-weight: 400;
  }}
  * {{ margin: 0; padding: 0; }}
  html, body {{ width: 1200px; height: 630px; overflow: hidden; }}
  body {{
    background: #F6F5F1;
    color: #171816;
    font-family: "IBM Plex Sans", sans-serif;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 0 96px;
    box-sizing: border-box;
    border-top: 10px solid #315C4C;
  }}
  .eyebrow {{
    font-family: "JetBrains Mono", monospace;
    font-size: 24px;
    letter-spacing: 0.08em;
    color: #315C4C;
    margin-bottom: 28px;
  }}
  .name {{ font-size: 96px; font-weight: 600; letter-spacing: -0.02em; }}
  .role {{ font-size: 44px; font-weight: 400; color: #62645F; margin-top: 14px; }}
  .domain {{
    position: absolute;
    bottom: 72px;
    left: 96px;
    font-family: "JetBrains Mono", monospace;
    font-size: 30px;
    color: #315C4C;
  }}
</style>
</head>
<body>
  <p class="eyebrow">BUSINESS SYSTEMS &amp; AUTOMATION</p>
  <p class="name">Eugene Holt</p>
  <p class="role">Software Engineer</p>
  <p class="domain">eugeneholt.co.za</p>
</body>
</html>
"""


def main() -> int:
    chromium = sys.argv[1] if len(sys.argv) > 1 else "chromium"
    with tempfile.TemporaryDirectory() as tmp:
        html_path = Path(tmp) / "og.html"
        html_path.write_text(HTML.format(fonts=FONTS))
        result = subprocess.run(
            [
                chromium,
                "--headless",
                "--disable-gpu",
                "--no-sandbox",
                "--hide-scrollbars",
                "--force-device-scale-factor=1",
                f"--screenshot={OUTPUT}",
                f"--window-size={WIDTH},{HEIGHT}",
                f"file://{html_path}",
            ],
            check=False,
            capture_output=True,
            text=True,
            timeout=120,
        )
        if result.returncode != 0:
            print(result.stdout, result.stderr, file=sys.stderr)
            return result.returncode
    size = OUTPUT.stat().st_size
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
