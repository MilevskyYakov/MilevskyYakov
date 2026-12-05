"""Builds preview.html: README rendered roughly like a GitHub dark profile."""
from pathlib import Path
root = Path(__file__).parent.resolve()
md = (root / "README.md").read_text(encoding="utf-8")
md = md.replace('src="assets/', f'src="{root}/assets/')
out = []
for ln in md.splitlines():
    t = ln.strip()
    out.append(f"<p>{t}</p>" if t and not t.startswith("<") else ln)
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#0d1117;color:#e6edf3;font:14px/1.6 -apple-system,Segoe UI,Helvetica,Arial,sans-serif}}
.box{{max-width:880px;margin:0 auto;border:1px solid #30363d;border-radius:6px;padding:24px}}
.hd{{font:12px ui-monospace,monospace;color:#8b949e;margin-bottom:12px}}
img{{max-width:100%;vertical-align:middle}} a img{{margin:2px 0}} summary{{cursor:pointer;margin:12px 0}}
</style></head><body><div class="box"><div class="hd">MilevskyYakov / README.md</div>
{chr(10).join(out)}
</div></body></html>"""
(root / "preview.html").write_text(html, encoding="utf-8")
