#!/usr/bin/env python3
"""
generate_index.py — Auto-generates homepage + recursive index pages
for a study-material folder tree (Board/Class/Subject/Book/Chapter).

Design tokens extracted from the reference chapter file:
  - Playfair Display headings, Nunito body, Inter fallback
  - dark-green→teal gradient hero with subtle shift animation
  - stat cards (alternating gradients), featured "Latest addition" banner
  - cards with colored left spine, hover lift, badge, meta row
  - footer with brand + contact + update timestamp
Breadcrumbs use RELATIVE paths so they work on GitHub Pages project sites.
"""

import os
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
IGNORE = {".git", ".github", "node_modules", "__pycache__", "scripts"}

BRAND = "AIM SMART"
CONTACT = "📞 9374724346 &nbsp;·&nbsp; 📧 aimsmartmaths@gmail.com"

# ---------- Shared CSS (extracted from reference chapter file) ----------
SHARED_CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
body {
  font-family: 'Nunito', 'Inter', sans-serif;
  background: linear-gradient(145deg, #e0f2fe 0%, #bae6fd 40%, #d5f5e3 100%);
  color:#0f172a; line-height:1.5; padding:24px 16px; min-height:100vh;
}
.container { max-width:1200px; margin:0 auto; }
@keyframes gradientShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
@keyframes fadeInUp {
  from { opacity:0; transform:translateY(20px); }
  to   { opacity:1; transform:translateY(0); }
}

/* HERO */
.hero {
  background: linear-gradient(135deg,#0a2e1a 0%,#1a4a2a 25%,#1e8449 60%,#0F766E 100%);
  background-size:300% 300%; animation: gradientShift 10s ease infinite;
  border-radius:24px; padding:40px 32px; margin-bottom:28px; text-align:center;
  color:white; box-shadow:0 12px 40px rgba(0,0,0,.25);
  border:1px solid rgba(255,255,255,.12); position:relative; overflow:hidden;
}
.hero::before {
  content:''; position:absolute; top:-50%; left:-50%; width:200%; height:200%;
  background: radial-gradient(ellipse at 30% 20%, rgba(30,132,73,.15) 0%, transparent 60%);
  pointer-events:none;
}
.hero-badge {
  background: rgba(30,132,73,.6); backdrop-filter: blur(8px);
  display:inline-block; padding:6px 22px; border-radius:40px;
  font-size:.8rem; font-weight:700; letter-spacing:1.5px; margin-bottom:14px;
  border:1px solid rgba(255,255,255,.15); position:relative; z-index:1;
}
.hero-brand {
  font-size:1.3rem; font-weight:900; letter-spacing:2px;
  background: rgba(255,255,255,.08); padding:6px 24px; border-radius:50px;
  backdrop-filter: blur(8px); display:inline-block; margin-bottom:10px;
  border:1px solid rgba(255,255,255,.08); position:relative; z-index:1;
}
.hero-brand span { color:#fcd34d; }
.hero h1 {
  font-family:'Playfair Display',serif; font-size:2.6rem; font-weight:900;
  margin-bottom:6px; text-shadow:0 4px 20px rgba(0,0,0,.3);
  position:relative; z-index:1; letter-spacing:.5px;
}
.hero h1 .highlight { color:#fcd34d; }
.hero .sub {
  font-size:1.05rem; opacity:.92; font-weight:600;
  position:relative; z-index:1;
  background: rgba(0,0,0,.2); display:inline-block;
  padding:4px 20px; border-radius:40px; backdrop-filter: blur(4px);
}
.hero .contact {
  margin-top:12px; font-size:.9rem; background: rgba(0,0,0,.25);
  display:inline-block; padding:6px 22px; border-radius:40px;
  backdrop-filter: blur(4px); border:1px solid rgba(255,255,255,.06);
  position:relative; z-index:1; font-weight:600;
}
.hero .hero-cta {
  margin-top:18px; position:relative; z-index:1;
  display:flex; flex-wrap:wrap; justify-content:center; gap:12px;
}
.btn-primary {
  background: linear-gradient(135deg,#fcd34d,#f59e0b); color:#0a1628;
  padding:10px 28px; border-radius:60px; font-weight:800; font-size:.95rem;
  text-decoration:none; display:inline-flex; align-items:center; gap:8px;
  box-shadow:0 4px 20px rgba(252,211,77,.35); transition:.3s;
}
.btn-primary:hover { transform:translateY(-3px) scale(1.02); box-shadow:0 6px 30px rgba(252,211,77,.5); }
.btn-secondary {
  background: rgba(255,255,255,.15); color:white; border:1px solid rgba(255,255,255,.2);
  padding:10px 28px; border-radius:60px; font-weight:700; font-size:.95rem;
  text-decoration:none; display:inline-flex; align-items:center; gap:8px;
  backdrop-filter: blur(8px); transition:.3s;
}
.btn-secondary:hover { background: rgba(255,255,255,.25); transform:translateY(-3px); }
.search {
  display:block; margin:20px auto 0; max-width:480px; width:100%;
  padding:12px 18px; border:none; border-radius:40px; font-size:15px;
  background: rgba(255,255,255,.95); box-shadow:0 4px 20px rgba(0,0,0,.15);
  position:relative; z-index:1;
}

/* STATS */
.stats-grid {
  display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr));
  gap:16px; margin-bottom:28px;
}
.stat-card {
  border-radius:20px; padding:18px 16px; text-align:center;
  box-shadow:0 4px 16px rgba(0,0,0,.04);
  border:1px solid rgba(255,255,255,.2); backdrop-filter: blur(4px);
  transition:.3s; animation: fadeInUp .6s ease forwards;
}
.stat-card:nth-child(1) { background: linear-gradient(135deg,#d6eaf8,#aed6f1); }
.stat-card:nth-child(2) { background: linear-gradient(135deg,#d5f5e3,#a9dfbf); }
.stat-card:nth-child(3) { background: linear-gradient(135deg,#fdebd0,#f5cba7); }
.stat-card:nth-child(4) { background: linear-gradient(135deg,#e8daef,#d2b4de); }
.stat-card:hover { transform:translateY(-4px); box-shadow:0 8px 30px rgba(0,0,0,.08); }
.stat-icon { font-size:2rem; margin-bottom:2px; }
.stat-number { font-size:2rem; font-weight:900; color:#0a1628; line-height:1.2; }
.stat-label { font-size:.85rem; font-weight:600; color:#1a3a5c; }
.stat-sub { font-size:.7rem; color:#555; margin-top:2px; }

/* FEATURED BANNER */
.featured-banner {
  background: linear-gradient(135deg,#1a2a3a,#0f766e,#1e8449);
  border-radius:20px; padding:24px 28px; margin-bottom:28px;
  display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between;
  gap:16px; border:1px solid rgba(255,255,255,.08);
  box-shadow:0 8px 32px rgba(15,118,110,.2);
  animation: fadeInUp .6s ease .25s both;
}
.featured-content { display:flex; flex-wrap:wrap; align-items:center; gap:16px; }
.featured-icon {
  font-size:3rem; background: rgba(255,255,255,.1); padding:10px 16px;
  border-radius:16px;
}
.featured-text h3 { color:#fcd34d; font-family:'Playfair Display',serif; font-size:1.4rem; margin-bottom:2px; }
.featured-text p { color: rgba(255,255,255,.85); font-size:.9rem; }
.featured-text .tags { display:flex; flex-wrap:wrap; gap:6px; margin-top:4px; }
.featured-text .tags span {
  background: rgba(255,255,255,.12); padding:2px 12px; border-radius:20px;
  font-size:.7rem; font-weight:600; color: rgba(255,255,255,.8);
}
.featured-actions { display:flex; gap:10px; flex-wrap:wrap; }
.btn-featured {
  background:#fcd34d; color:#0a1628; padding:8px 22px; border-radius:40px;
  font-weight:800; font-size:.85rem; text-decoration:none;
  display:inline-flex; align-items:center; gap:6px;
  box-shadow:0 4px 16px rgba(252,211,77,.3); transition:.3s;
}
.btn-featured:hover { transform:translateY(-2px) scale(1.02); }
.btn-featured-outline {
  background: transparent; color:white; border:1px solid rgba(255,255,255,.3);
  padding:8px 22px; border-radius:40px; font-weight:700; font-size:.85rem;
  text-decoration:none; display:inline-flex; align-items:center; gap:6px;
  transition:.3s;
}
.btn-featured-outline:hover { background: rgba(255,255,255,.1); transform:translateY(-2px); }

/* SECTION HEADER + GRID */
.section-header {
  display:flex; justify-content:space-between; align-items:center;
  margin-bottom:16px; flex-wrap:wrap; gap:8px;
}
.section-header h2 { font-family:'Playfair Display',serif; font-size:1.6rem; color:#0a1628; }
.section-header .view-all {
  color:#0f766e; font-weight:700; font-size:.9rem; text-decoration:none;
  padding:4px 14px; border-radius:30px; background: rgba(15,118,110,.08);
}
.section-header .view-all:hover { background: rgba(15,118,110,.15); }

.grid {
  display:grid; gap:18px; margin-bottom:28px;
  grid-template-columns:repeat(auto-fill,minmax(240px,1fr));
}
.card {
  display:block; border-radius:20px; padding:18px 16px 16px;
  text-decoration:none; color:inherit; position:relative; overflow:hidden;
  box-shadow:0 4px 16px rgba(0,0,0,.04); border:1px solid rgba(0,0,0,.04);
  transition:.3s ease; animation: fadeInUp .5s ease forwards;
  background: linear-gradient(135deg,#d6eaf8,#aed6f1);
}
.card:nth-child(3n+2) { background: linear-gradient(135deg,#e8daef,#d2b4de); }
.card:nth-child(3n+3) { background: linear-gradient(135deg,#d5f5e3,#a9dfbf); }
.card::before {
  content:''; position:absolute; top:0; left:0; width:6px; height:100%;
  background: linear-gradient(180deg,#1E8449,#0F766E);
  border-radius:0 4px 4px 0; transition:.3s;
}
.card:hover { transform:translateY(-6px); box-shadow:0 12px 36px rgba(0,0,0,.08); border-color: rgba(15,118,110,.15); }
.card:hover::before { width:8px; }
.card .card-top {
  display:flex; justify-content:space-between; align-items:flex-start;
  margin-bottom:8px; padding-left:6px;
}
.card .card-icon { font-size:2rem; }
.card .card-status {
  font-size:.65rem; font-weight:700; padding:2px 10px; border-radius:20px;
  background: rgba(255,255,255,.7); color:#1E8449;
}
.card .card-title { font-weight:800; font-size:1.05rem; color:#0a1628; padding-left:6px; margin-bottom:2px; }
.card .card-meta {
  display:flex; flex-wrap:wrap; gap:4px 10px; padding-left:6px;
  font-size:.72rem; color:#555; margin-bottom:6px;
}
.card .card-meta span { display:flex; align-items:center; gap:3px; }
.card .card-foot {
  font-size:.7rem; font-weight:700; color:#444;
  padding-left:6px; border-top:1px dashed rgba(0,0,0,.1);
  padding-top:6px; margin-top:6px;
}

/* FILE CARDS */
.file-card {
  display:flex; align-items:center; gap:10px;
  background:white; border-radius:16px; padding:14px 18px;
  text-decoration:none; color:inherit;
  box-shadow:0 2px 12px rgba(0,0,0,.06); border-left:5px solid #0F766E;
  transition: transform .2s;
}
.file-card:hover { transform:translateX(6px); box-shadow:0 4px 20px rgba(0,0,0,.1); }
.file-card .file-icon { font-size:1.4rem; }
.file-card .file-title { font-weight:700; color:#0a1628; word-break:break-word; }

/* BREADCRUMB */
.breadcrumb {
  background: rgba(255,255,255,.75); border-radius:40px; padding:10px 22px;
  margin-bottom:20px; font-size:.85rem; font-weight:600;
  display:flex; flex-wrap:wrap; gap:6px; align-items:center;
  backdrop-filter: blur(8px); border:1px solid rgba(0,0,0,.04);
}
.breadcrumb a { color:#0F766E; text-decoration:none; }
.breadcrumb a:hover { text-decoration:underline; }
.breadcrumb .sep { color:#999; }
.breadcrumb .current { font-weight:700; color:#0a1628; }

/* QUICK ACCESS */
.quick-access {
  display:flex; flex-wrap:wrap; gap:12px; margin-top:8px; margin-bottom:20px;
  padding:16px 20px; background: rgba(255,255,255,.6);
  backdrop-filter: blur(12px); border-radius:60px;
  border:1px solid rgba(255,255,255,.3); justify-content:center;
  animation: fadeInUp .6s ease .35s both;
}
.quick-access a {
  padding:6px 18px; border-radius:30px; font-weight:700; font-size:.8rem;
  text-decoration:none; color:#0a1628;
  display:inline-flex; align-items:center; gap:6px;
  background: rgba(255,255,255,.5); transition:.2s;
}
.quick-access a:hover {
  background:#0f766e; color:white; transform:translateY(-2px);
  box-shadow:0 4px 16px rgba(15,118,110,.2);
}

/* FOOTER */
.footer {
  background: linear-gradient(135deg,#0a2e1a 0%,#1a4a2a 40%,#1E8449 80%,#0F766E 100%);
  color:white; text-align:center; padding:28px 32px; border-radius:24px;
  margin-top:36px; border:1px solid rgba(255,255,255,.08);
  box-shadow:0 8px 40px rgba(0,0,0,.2);
}
.footer .brand { font-size:1.1rem; font-weight:700; letter-spacing:1px; }
.footer .brand span { color:#fcd34d; }
.footer .sub-text { font-size:.85rem; opacity:.85; margin-top:4px; }
.footer .contact-row { margin-top:6px; font-size:.9rem; opacity:.9; }

@media (max-width:768px) {
  .hero h1 { font-size:1.6rem; } .hero { padding:28px 18px; }
  .stats-grid { grid-template-columns:repeat(2,1fr); }
  .featured-banner { flex-direction:column; text-align:center; }
  .featured-content { justify-content:center; }
  .grid { grid-template-columns:repeat(auto-fill,minmax(160px,1fr)); }
  .quick-access { border-radius:30px; padding:12px 16px; gap:6px; }
}
@media (max-width:480px) {
  .stats-grid { grid-template-columns:1fr 1fr; gap:10px; }
  .stat-number { font-size:1.6rem; }
  .grid { grid-template-columns:1fr 1fr; gap:12px; }
  .card { padding:12px 10px; }
  .card .card-title { font-size:.85rem; }
}
"""

FONTS_AND_HEAD = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,600;14..32,800&family=Playfair+Display:wght@700;900&family=Nunito:wght@400;600;700;800&display=swap" rel="stylesheet">
"""

# ---------- Helpers ----------
def list_subdirs(path):
    return sorted([d for d in os.listdir(path)
                   if os.path.isdir(os.path.join(path, d)) and d not in IGNORE])

def list_htmls(path):
    return sorted([f for f in os.listdir(path)
                   if f.lower().endswith((".html",".htm")) and f != "index.html"])

def count_materials(path):
    n = 0
    for r,_,fs in os.walk(path):
        n += sum(1 for f in fs if f.lower().endswith((".html",".htm")) and f != "index.html")
    return n

def latest_mtime(path):
    latest = 0
    for r,_,fs in os.walk(path):
        for f in fs:
            if f.lower().endswith((".html",".htm")) and f != "index.html":
                latest = max(latest, os.path.getmtime(os.path.join(r,f)))
    return latest

def fmt_date(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else "—"

def find_latest_chapter(root):
    """Returns (board, class, subject, book, chapter, ts) of most recently modified chapter folder."""
    best = (None, None, None, None, None, 0)
    for board in list_subdirs(root):
        bp = os.path.join(root, board)
        for cls in list_subdirs(bp):
            cp = os.path.join(bp, cls)
            for sub in list_subdirs(cp):
                sp = os.path.join(cp, sub)
                for book in list_subdirs(sp):
                    bk = os.path.join(sp, book)
                    for ch in list_subdirs(bk):
                        chp = os.path.join(bk, ch)
                        ts = latest_mtime(chp)
                        if ts > best[5]:
                            best = (board, cls, sub, book, ch, ts)
    return best

# ---------- Page builders ----------
def build_page(title, body_html):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
{FONTS_AND_HEAD}
<style>{SHARED_CSS}</style>
</head>
<body>
<div class="container">
{body_html}
<div class="footer">
  <div class="brand">🏫 <span>{BRAND}</span> EDUCATION</div>
  <div class="contact-row">{CONTACT}</div>
  <div class="sub-text">Auto-updated on {datetime.now().strftime('%Y-%m-%d %H:%M')}</div>
</div>
</div>
</body>
</html>"""

def build_breadcrumb(rel_parts):
    """Relative-path breadcrumb — works on GitHub Pages project sites."""
    if not rel_parts:
        return ""
    up = "../" * len(rel_parts)
    crumbs = [f'<a href="{up}index.html">🏠 Home</a>']
    for i, part in enumerate(rel_parts):
        crumbs.append('<span class="sep">›</span>')
        if i == len(rel_parts) - 1:
            crumbs.append(f'<span class="current">{part}</span>')
        else:
            up_n = "../" * (len(rel_parts) - i - 1)
            crumbs.append(f'<a href="{up_n}index.html">{part}</a>')
    return '<div class="breadcrumb">' + ''.join(crumbs) + '</div>'

def write_index_for_dir(dirpath, rel_parts):
    subdirs = list_subdirs(dirpath)
    htmls = list_htmls(dirpath)
    if not subdirs and not htmls:
        return
    title = rel_parts[-1] if rel_parts else BRAND
    crumb = build_breadcrumb(rel_parts)

    cards = ""
    for d in subdirs:
        full = os.path.join(dirpath, d)
        n = count_materials(full)
        cards += f'''
        <a class="card" href="{d}/index.html">
          <div class="card-top"><span class="card-icon">📁</span><span class="card-status">Open</span></div>
          <div class="card-title">{d}</div>
          <div class="card-meta"><span>📄 {n} material{'s' if n!=1 else ''}</span></div>
          <div class="card-foot">Updated {fmt_date(latest_mtime(full))}</div>
        </a>'''

    files = ""
    for f in htmls:
        files += f'''
        <a class="file-card" href="{f}">
          <span class="file-icon">📄</span>
          <span class="file-title">{f}</span>
        </a>'''

    body = f'''
    <div class="hero">
      <div class="hero-badge">📘 STUDY MATERIALS</div>
      <div class="hero-brand">🏫 <span>{BRAND}</span></div>
      <h1>{title}</h1>
      <div class="sub">{len(subdirs)} folders · {len(htmls)} files</div>
      <div class="contact">{CONTACT}</div>
    </div>
    {crumb}
    <div class="section-header"><h2>📂 Contents</h2></div>
    <div class="grid">{cards}</div>
    {('<div class="section-header"><h2>📄 Files</h2></div><div class="grid">' + files + '</div>') if files else ''}
    '''
    html = build_page(f"{title} — {BRAND}", body)
    with open(os.path.join(dirpath,"index.html"),"w",encoding="utf-8") as fh:
        fh.write(html)
    print(f"  wrote {os.path.join(dirpath,'index.html')}")

def walk_and_generate(dirpath, rel_parts):
    for d in list_subdirs(dirpath):
        walk_and_generate(os.path.join(dirpath,d), rel_parts+[d])
    write_index_for_dir(dirpath, rel_parts)

# ---------- Homepage ----------
def generate_homepage():
    boards = list_subdirs(ROOT)
    total_classes = 0
    total_materials = 0
    for b in boards:
        bp = os.path.join(ROOT, b)
        total_classes += len(list_subdirs(bp))
        total_materials += count_materials(bp)
    total_boards = len(boards)

    # Featured banner: latest chapter
    fb, fc, fs, fbk, fch, fts = find_latest_chapter(ROOT)
    if fb:
        feat_url = f"{fb}/{fc}/{fs}/{fbk}/{fch}/index.html"
        featured = f'''
        <div class="featured-banner">
          <div class="featured-content">
            <div class="featured-icon">🆕</div>
            <div class="featured-text">
              <h3>Latest addition</h3>
              <p>📚 {fb} › {fc} › {fs} › {fbk}</p>
              <div class="tags">
                <span>🧪 {fch}</span>
                <span>🕒 Updated {fmt_date(fts)}</span>
              </div>
            </div>
          </div>
          <div class="featured-actions">
            <a href="{feat_url}" class="btn-featured">📖 Open</a>
            <a href="{fb}/index.html" class="btn-featured-outline">🏛️ View Board</a>
          </div>
        </div>'''
    else:
        featured = ""

    cards = ""
    for b in boards:
        bp = os.path.join(ROOT, b)
        n_cls = len(list_subdirs(bp))
        n_mat = count_materials(bp)
        cards += f'''
        <a class="card" href="{b}/index.html">
          <div class="card-top"><span class="card-icon">🏛️</span><span class="card-status">Open</span></div>
          <div class="card-title">{b}</div>
          <div class="card-meta"><span>🎓 {n_cls} Classes</span><span>📄 {n_mat} materials</span></div>
          <div class="card-foot">Updated {fmt_date(latest_mtime(bp))}</div>
        </a>'''

    body = f'''
    <div class="hero">
      <div class="hero-badge">📘 CBSE • ICSE • STATE BOARDS</div>
      <div class="hero-brand">🏫 <span>{BRAND}</span> EDUCATION</div>
      <h1>📚 Study <span class="highlight">Hub</span></h1>
      <div class="sub">Select your board to begin your learning journey</div>
      <div class="contact">{CONTACT}</div>
      <div class="hero-cta">
        <a href="#boards" class="btn-primary">⭐ Explore Boards</a>
        <a href="{boards[0]}/index.html" class="btn-secondary">📖 Start Learning</a>
      </div>
      <input class="search" id="search" placeholder="🔍 Search board...">
    </div>

    <div class="stats-grid">
      <div class="stat-card">
        <div class="stat-icon">🏛️</div>
        <div class="stat-number">{total_boards}</div>
        <div class="stat-label">Boards</div>
        <div class="stat-sub">CBSE • ICSE • more</div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">🎓</div>
        <div class="stat-number">{total_classes}</div>
        <div class="stat-label">Classes</div>
        <div class="stat-sub">across boards</div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">📄</div>
        <div class="stat-number">{total_materials}</div>
        <div class="stat-label">Materials</div>
        <div class="stat-sub">HTML chapters & tools</div>
      </div>
      <div class="stat-card">
        <div class="stat-icon">⭐</div>
        <div class="stat-number">100%</div>
        <div class="stat-label">Interactive</div>
        <div class="stat-sub">Board • Practice • Quiz</div>
      </div>
    </div>

    {featured}

    <div id="boards" class="section-header"><h2>📚 Available Boards</h2></div>
    <div class="grid" id="grid">{cards}</div>

    <div class="quick-access">
      <a href="#boards">🏛️ Boards</a>
      <a href="#boards">📄 Materials</a>
      <a href="mailto:aimsmartmaths@gmail.com">📧 Contact</a>
    </div>

    <script>
      document.getElementById('search').addEventListener('input', e => {{
        const q = e.target.value.toLowerCase();
        document.querySelectorAll('#grid .card').forEach(c => {{
          c.style.display = c.textContent.toLowerCase().includes(q) ? '' : 'none';
        }});
      }});
    </script>
    '''
    html = build_page(f"{BRAND} Study Hub", body)
    with open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8") as fh:
        fh.write(html)
    print(f"  wrote {os.path.join(ROOT,'index.html')}")

# ---------- Main ----------
if __name__ == "__main__":
    print("Generating index pages...")
    generate_homepage()
    walk_and_generate(ROOT, [])
    print("Done.")
