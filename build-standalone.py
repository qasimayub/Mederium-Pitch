"""Writes mederium-pitch.html: index.html with every assets/ file embedded as a data URI,
so the single file can be copied anywhere and opened offline."""
import base64, mimetypes, pathlib, re

root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
cache = {}

def data_uri(path):
    if path not in cache:
        mime = mimetypes.guess_type(path)[0] or ("font/woff2" if path.endswith(".woff2") else "application/octet-stream")
        cache[path] = f"data:{mime};base64," + base64.b64encode((root / path).read_bytes()).decode()
    return cache[path]

html = re.sub(r'(src|poster|href)="(assets/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', html)
html = re.sub(r'url\("(assets/[^"]+)"\)', lambda m: f'url("{data_uri(m.group(1))}")', html)
assert "assets/" not in html, "a reference to assets/ was not embedded"
out = root / "mederium-pitch.html"
out.write_text(html, encoding="utf-8")
print(f"{out.name}: {out.stat().st_size / 1e6:.1f} MB, {len(cache)} files embedded")
