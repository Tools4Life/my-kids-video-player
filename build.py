# Builds index.html (support) and privacy.html from ../appstore/*.md. Run: python3 site/build.py
import html, re, pathlib

root = pathlib.Path(__file__).resolve().parent
src = root.parent / "appstore"

def inline(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"_(.+?)_", r"<em>\1</em>", t)
    t = re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+)", r'<a href="mailto:\1">\1</a>', t)
    return t

def body(md):
    """Turns the simple markdown into sections: each **bold lead** paragraph starts a card."""
    lines = md.strip().splitlines()
    title = lines[0].lstrip("# ").strip()
    out, inlist = [], False
    for line in lines[1:]:
        if line.startswith("- "):
            if not inlist:
                out.append("<ul>"); inlist = True
            out.append(f"<li>{inline(line[2:])}</li>")
            continue
        if inlist:
            out.append("</ul>"); inlist = False
        if line.strip():
            out.append(f"<p>{inline(line)}</p>")
    if inlist:
        out.append("</ul>")
    return title, "\n".join(out)

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="icon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<style>
  :root {{ --ink:#1d2433; --soft:#5b6478; --card:#ffffff; --coral:#f0645a; --sky1:#8fd0fb; --sky2:#e7f5ff; --line:#e6ebf2; }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --ink:#eef1f7; --soft:#a9b1c2; --card:#1e2330; --sky1:#1b2a5c; --sky2:#141826; --line:#2c3344; --coral:#ff7a70; }}
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font:17px/1.6 -apple-system, "SF Pro Rounded", system-ui, sans-serif; color:var(--ink);
         background:linear-gradient(180deg, var(--sky1) 0, var(--sky2) 360px) no-repeat, var(--sky2); min-height:100vh; }}
  header {{ text-align:center; padding:48px 20px 24px; }}
  header img {{ width:112px; height:112px; border-radius:26px; box-shadow:0 10px 30px rgba(20,40,80,.25); }}
  header h1 {{ font-size:28px; margin:18px 0 4px; letter-spacing:-.01em; }}
  header p {{ margin:0; color:var(--soft); }}
  nav {{ display:flex; justify-content:center; gap:10px; margin-top:20px; }}
  nav a {{ text-decoration:none; color:var(--ink); background:var(--card); padding:8px 18px; border-radius:999px;
          font-weight:600; font-size:15px; box-shadow:0 2px 8px rgba(20,40,80,.10); }}
  nav a.on {{ background:var(--coral); color:#fff; }}
  main {{ max-width:680px; margin:0 auto 48px; padding:0 20px; }}
  .card {{ background:var(--card); border-radius:22px; padding:8px 28px 20px; box-shadow:0 6px 24px rgba(20,40,80,.10); }}
  .card p:has(> strong:first-child) {{ margin-top:22px; }}
  strong {{ color:var(--ink); }}
  ul {{ padding-left:20px; }} li {{ margin:6px 0; }} li::marker {{ color:var(--coral); }}
  a {{ color:var(--coral); }}
  footer {{ text-align:center; color:var(--soft); font-size:14px; padding:0 20px 40px; }}
</style>
</head>
<body>
<header>
  <img src="icon.png" alt="My Kids Video Player app icon">
  <h1>My Kids Video Player</h1>
  <p>A calm, offline video player for your own videos.</p>
  <nav><a href="index.html"{support_on}>Support</a><a href="privacy.html"{privacy_on}>Privacy Policy</a></nav>
</header>
<main><div class="card">
<h2>{title}</h2>
{content}
</div></main>
<footer>© 2026 Daily Faith Studio</footer>
</body>
</html>
"""

for md, out, which in [("support.md", "index.html", "support"), ("privacy-policy.md", "privacy.html", "privacy")]:
    title, content = body((src / md).read_text())
    title = title.replace("My Kids Video Player — ", "").replace(" — My Kids Video Player", "")
    (root / out).write_text(PAGE.format(
        title=title, content=content,
        support_on=' class="on"' if which == "support" else "",
        privacy_on=' class="on"' if which == "privacy" else ""))
print("built")
