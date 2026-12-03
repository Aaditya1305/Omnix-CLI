# README assets

The Omnix logo is copied from the repository's existing
[brand asset](../../web_app/website/public/brand/omnix-logo.png).
The screenshots show live ANSI output from Omnix running in a 116 × 34
pseudo-terminal. The script renders terminal cells as PNGs with a fixed palette
and a monospace font. It uses a disposable workspace and makes no provider calls.

From the repository root, [build the native binary](../../README.md#build-from-source)
and run:

```sh
uv run --no-project --with pillow --with pyte python scripts/capture-readme.py
```

Set `OMNIX_SCREENSHOT_FONT` to a monospace TTF or TTC if the default Menlo or
DejaVu Sans Mono fonts are unavailable.
