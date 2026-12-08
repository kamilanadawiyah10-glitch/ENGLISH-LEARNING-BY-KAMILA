"""Gabungkan index.html + semua file data menjadi satu file offline: fluent-english-offline.html"""
import re, pathlib
root = pathlib.Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
def inline(m):
    js = (root / m.group(1)).read_text(encoding="utf-8").replace("</script", "<\\/script")
    return "<script>\n" + js + "\n</script>"
out = re.sub(r'<script src="([\w.-]+\.js)"></script>', inline, html)
(root / "fluent-english-offline.html").write_text(out, encoding="utf-8")
print("OK", len(out) // 1024, "KB")
