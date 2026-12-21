"""สร้างหน้าเว็บนโยบายจาก play/privacy-policy.md → play/site/privacy.html (รัน: python3 play/site/build.py)"""
import html, re, pathlib
root = pathlib.Path(__file__).resolve().parent
md = (root.parent / "privacy-policy.md").read_text(encoding="utf-8")

def inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+)", r'<a href="mailto:\1">\1</a>', t)

out, in_list = [], False
for line in md.splitlines():
    s = line.strip()
    if s.startswith("- "):
        if not in_list: out.append("<ul>"); in_list = True
        out.append(f"<li>{inline(s[2:])}</li>"); continue
    if in_list: out.append("</ul>"); in_list = False
    if not s: continue
    if s == "---": out.append('<hr id="en">'); continue
    m = re.match(r"(#+) (.*)", s)
    if m:
        n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); continue
    out.append(f"<p>{inline(s)}</p>")
if in_list: out.append("</ul>")

page = f"""<!doctype html>
<html lang="th"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>นโยบายความเป็นส่วนตัว · มูตังค์</title>
<link rel="icon" href="icon-512.png">
<style>
:root {{ --bg:#EEF3F1; --surface:#FFFFFF; --fg:#14211D; --muted:#5B6D67; --line:#CFDAD6; --accent:#0E5C4C; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#000000; --surface:#15201D; --fg:#E4EEEA; --muted:#93A8A1; --line:#2A3A35; --accent:#5CC3A8; }} }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--fg); font:16px/1.7 "IBM Plex Sans Thai",system-ui,sans-serif; }}
main {{ max-width:760px; margin:0 auto; padding:24px 16px 64px; }}
header {{ display:flex; align-items:center; gap:12px; margin-bottom:8px; }}
header img {{ width:48px; height:48px; border-radius:12px; }}
nav a {{ color:var(--accent); margin-right:16px; font-size:14px; }}
article {{ background:var(--surface); border:1px solid var(--line); border-radius:16px; padding:8px 20px 20px; margin-top:16px; }}
h1 {{ font-size:24px; line-height:1.3; margin:20px 0 4px; }}
h2 {{ font-size:18px; margin:24px 0 4px; color:var(--accent); }}
p, li {{ color:var(--fg); }} ul {{ padding-left:20px; }}
h1 + p {{ color:var(--muted); font-size:14px; }}
hr {{ border:0; border-top:1px solid var(--line); margin:32px 0 8px; }}
a {{ color:var(--accent); }}
</style></head>
<body><main>
<header><img src="icon-512.png" alt=""><strong>มูตังค์</strong></header>
<nav><a href="#">ภาษาไทย</a><a href="#en">English</a></nav>
<article>
{chr(10).join(out)}
</article>
</main></body></html>
"""
(root / "privacy.html").write_text(page, encoding="utf-8")
(root / "index.html").write_text(page.replace("<title>นโยบายความเป็นส่วนตัว · มูตังค์</title>", "<title>มูตังค์</title>"), encoding="utf-8")
print("ok", len(page))
