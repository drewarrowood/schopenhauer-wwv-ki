#!/usr/bin/env python3
"""
Static bilingual HTML generator for:
  Die Welt als Wille und Vorstellung, neu erwogen im Zeitalter der rechnenden Maschinen
Reads tools/plan_data.json + de/ + en/ and writes static HTML to site/.
Zero external dependencies (Python 3 stdlib only).
"""
import html, json, os, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN_PATH = ROOT / "tools" / "plan_data.json"
SITE_DIR = ROOT / "site"
CHAPTERS_DIR = SITE_DIR / "chapters"

def count_words(text: str) -> int:
    # Strip markdown syntax lightly for honest prose word count
    cleaned = re.sub(r"`[^`]+`", lambda m: m.group(0), text)
    return len(re.findall(r"\S+", cleaned))

def inline_md(s: str) -> str:
    s = html.escape(s, quote=False)
    # Inline code (citations)
    s = re.sub(r"`([^`]+)`", lambda m: f'<code class="cite">{m.group(1)}</code>', s)
    # Bold + italic
    s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", s)
    # Bold
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    # Italic
    s = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", s)
    return s

def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out = []
    in_ul = False
    in_ol = False
    in_bq = False
    para = []

    def flush_para():
        nonlocal para
        if para:
            out.append(f"<p>{inline_md(' '.join(para))}</p>")
            para = []

    def close_lists():
        nonlocal in_ul, in_ol, in_bq
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False
        if in_bq:
            out.append("</blockquote>")
            in_bq = False

    for raw in lines:
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            flush_para()
            close_lists()
            continue
        if re.match(r"^---+$", stripped):
            flush_para()
            close_lists()
            out.append("<hr>")
            continue
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            flush_para()
            close_lists()
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{inline_md(hm.group(2))}</h{lvl}>")
            continue
        if stripped.startswith("> "):
            flush_para()
            if in_ul or in_ol: close_lists()
            if not in_bq:
                out.append("<blockquote>")
                in_bq = True
            out.append(f"<p>{inline_md(stripped[2:])}</p>")
            continue
        ulm = re.match(r"^[-*]\s+(.*)$", stripped)
        if ulm:
            flush_para()
            if in_ol or in_bq: close_lists()
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{inline_md(ulm.group(1))}</li>")
            continue
        olm = re.match(r"^\d+\.\s+(.*)$", stripped)
        if olm:
            flush_para()
            if in_ul or in_bq: close_lists()
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{inline_md(olm.group(1))}</li>")
            continue
        para.append(stripped)

    flush_para()
    close_lists()
    return "\n".join(out)

CSS = """
:root {
  --bg: #faf7f0;
  --paper: #fffdf8;
  --ink: #1e1b18;
  --muted: #5c554c;
  --rule: #ddd4c3;
  --accent: #7a2618;
  --written-bg: #e4f0e6;
  --written-fg: #1d592b;
  --planned-bg: #edeae2;
  --planned-fg: #665e53;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font-family: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, "Times New Roman", serif;
  font-size: 18px;
  line-height: 1.68;
}
.wrap {
  max-width: 960px;
  margin: 0 auto;
  padding: 2rem 1.5rem 4rem;
}
.wrap.wide { max-width: 1320px; }
header.site-header {
  border-bottom: 2px solid var(--ink);
  padding-bottom: 1.25rem;
  margin-bottom: 2rem;
}
header.site-header h1 {
  font-size: 2rem;
  line-height: 1.2;
  margin: 0 0 0.35rem;
  letter-spacing: -0.01em;
}
header.site-header .en-sub {
  font-size: 1.15rem;
  color: var(--muted);
  font-style: italic;
  margin: 0 0 0.8rem;
}
.notice {
  background: var(--paper);
  border: 1px solid var(--rule);
  border-left: 4px solid var(--accent);
  padding: 0.9rem 1.15rem;
  font-size: 0.92rem;
  color: var(--muted);
  margin-bottom: 1.5rem;
}
.progress-box {
  background: var(--paper);
  border: 1px solid var(--rule);
  padding: 1rem 1.25rem;
  margin-bottom: 2rem;
}
.progress-bar-bg {
  height: 10px;
  background: var(--rule);
  border-radius: 5px;
  overflow: hidden;
  margin: 0.5rem 0 0.6rem;
}
.progress-bar-fill {
  height: 100%;
  background: var(--accent);
}
.stats-row {
  display: flex;
  flex-wrap: wrap;
  gap: 1.25rem;
  font-size: 0.9rem;
  color: var(--muted);
}
.part-block { margin-bottom: 2.5rem; }
.part-block h2 {
  font-size: 1.45rem;
  border-bottom: 1px solid var(--rule);
  padding-bottom: 0.3rem;
  margin-bottom: 0.35rem;
}
.part-sub { font-size: 0.92rem; color: var(--muted); font-style: italic; margin: 0 0 0.9rem; }
table.toc {
  width: 100%;
  border-collapse: collapse;
  background: var(--paper);
  border: 1px solid var(--rule);
  font-size: 0.94rem;
}
table.toc th, table.toc td {
  padding: 0.55rem 0.7rem;
  border-bottom: 1px solid var(--rule);
  text-align: left;
  vertical-align: top;
}
table.toc th { background: #f3eee3; font-weight: 600; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }
table.toc a { color: var(--ink); text-decoration: none; font-weight: 600; }
table.toc a:hover { color: var(--accent); text-decoration: underline; }
.toc-en { display: block; font-size: 0.86rem; color: var(--muted); font-weight: normal; font-style: italic; margin-top: 0.15rem; }
.badge {
  display: inline-block;
  padding: 0.12rem 0.5rem;
  border-radius: 999px;
  font-family: system-ui, -apple-system, sans-serif;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
.badge-written { background: var(--written-bg); color: var(--written-fg); }
.badge-planned { background: var(--planned-bg); color: var(--planned-fg); }
.num { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
nav.chapter-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.75rem;
  padding: 0.75rem 0;
  border-top: 1px solid var(--rule);
  border-bottom: 1px solid var(--rule);
  margin: 1rem 0 1.75rem;
  font-family: system-ui, -apple-system, sans-serif;
  font-size: 0.88rem;
}
nav.chapter-nav a { color: var(--accent); text-decoration: none; }
nav.chapter-nav a:hover { text-decoration: underline; }
.toggle-btn {
  background: var(--paper);
  border: 1px solid var(--rule);
  padding: 0.3rem 0.75rem;
  border-radius: 4px;
  cursor: pointer;
  font-family: system-ui, -apple-system, sans-serif;
  font-size: 0.82rem;
  color: var(--ink);
}
.toggle-btn:hover { border-color: var(--accent); color: var(--accent); }
.bilingual.side-by-side {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2.25rem;
  align-items: start;
}
@media (max-width: 900px) {
  .bilingual.side-by-side { grid-template-columns: 1fr; }
}
.lang-pane {
  background: var(--paper);
  border: 1px solid var(--rule);
  padding: 1.75rem 2rem;
  margin-bottom: 2rem;
}
.lang-label {
  font-family: system-ui, -apple-system, sans-serif;
  font-size: 0.76rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent);
  border-bottom: 1px solid var(--rule);
  padding-bottom: 0.4rem;
  margin-bottom: 1.1rem;
}
.lang-pane h1 { font-size: 1.65rem; margin-top: 0; }
.lang-pane h2 { font-size: 1.3rem; margin-top: 1.6rem; }
.lang-pane h3 { font-size: 1.1rem; color: var(--muted); }
.lang-pane p { text-align: justify; hyphens: auto; margin: 0 0 1rem; }
.lang-pane blockquote { border-left: 3px solid var(--accent); margin: 1rem 0; padding: 0.25rem 1rem; color: var(--muted); }
code.cite {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.78em;
  background: #f2ede2;
  padding: 0.08rem 0.3rem;
  border-radius: 3px;
  color: #4a3f35;
  word-break: break-word;
}
.planned-card {
  background: var(--paper);
  border: 1px dashed var(--rule);
  padding: 1.5rem 2rem;
}
footer.site-footer {
  margin-top: 3rem;
  padding-top: 1rem;
  border-top: 1px solid var(--rule);
  font-size: 0.85rem;
  color: var(--muted);
}
"""

def main():
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    if SITE_DIR.exists():
        shutil.rmtree(SITE_DIR)
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    (SITE_DIR / "style.css").write_text(CSS.strip() + "\n", encoding="utf-8")

    flat = []
    for part in plan["parts"]:
        for sec in part["sections"]:
            de_file = ROOT / sec["de_path"]
            en_file = ROOT / sec["en_path"]
            de_txt = de_file.read_text(encoding="utf-8") if de_file.exists() else ""
            en_txt = en_file.read_text(encoding="utf-8") if en_file.exists() else ""
            de_wc = count_words(de_txt) if de_txt.strip() else 0
            en_wc = count_words(en_txt) if en_txt.strip() else 0
            written = de_wc > 50 and en_wc > 50
            flat.append({
                "part": part,
                "sec": sec,
                "de_txt": de_txt,
                "en_txt": en_txt,
                "de_wc": de_wc,
                "en_wc": en_wc,
                "status": "written" if written else "planned",
            })

    total_budget = sum(x["sec"]["budget_de"] for x in flat)
    total_de = sum(x["de_wc"] for x in flat)
    total_en = sum(x["en_wc"] for x in flat)
    written_count = sum(1 for x in flat if x["status"] == "written")
    pct = min(100.0, (total_de / total_budget * 100.0) if total_budget else 0.0)

    # Write chapter pages
    for i, item in enumerate(flat):
        sec = item["sec"]
        part = item["part"]
        prev_link = f'<a href="{flat[i-1]["sec"]["slug"]}.html">&larr; {html.escape(flat[i-1]["sec"]["code"])}</a>' if i > 0 else "<span></span>"
        next_link = f'<a href="{flat[i+1]["sec"]["slug"]}.html">{html.escape(flat[i+1]["sec"]["code"])} &rarr;</a>' if i + 1 < len(flat) else "<span></span>"
        badge = f'<span class="badge badge-{item["status"]}">{item["status"]}</span>'

        nav_html = f"""<nav class="chapter-nav">
  <div>{prev_link}</div>
  <div><a href="../index.html">Inhaltsverzeichniß / Contents</a> &nbsp;&middot;&nbsp; {badge} &nbsp;&middot;&nbsp; <button class="toggle-btn" onclick="toggleLayout()">Ansicht wechseln / Toggle Side-by-Side</button></div>
  <div>{next_link}</div>
</nav>"""

        if item["status"] == "written":
            body_html = f"""<div id="bilingual" class="bilingual">
  <article class="lang-pane" lang="de">
    <div class="lang-label">Deutsch &middot; Eigene Fassung des Bildnisses ({item["de_wc"]:,} Wörter / Budget {sec["budget_de"]:,})</div>
    {md_to_html(item["de_txt"])}
  </article>
  <article class="lang-pane" lang="en">
    <div class="lang-label">English &middot; Faithful Modern Translation ({item["en_wc"]:,} words)</div>
    {md_to_html(item["en_txt"])}
  </article>
</div>"""
        else:
            themes_li = "".join(f"<li>{html.escape(t)}</li>" for t in sec["ai_themes"])
            members_str = html.escape(", ".join(sec["members"]))
            body_html = f"""<div class="planned-card">
  <p><strong>Status:</strong> {badge} &nbsp;&middot;&nbsp; <strong>German Word Budget (from Bd. I):</strong> {sec["budget_de"]:,} words</p>
  <p><strong>Original WWV Bd. I parallel:</strong> {html.escape(sec["orig_topic"])}</p>
  <p><strong>House XV members mapped to this section:</strong> {members_str}</p>
  <h3>Planned AI Themes</h3>
  <ul>{themes_li}</ul>
  <p><em>This section is scheduled in <code>PLAN.md</code> and will be composed first in Schopenhauer's 19th-century German (<code>{html.escape(sec["de_path"])}</code>) with a complete English translation (<code>{html.escape(sec["en_path"])}</code>).</em></p>
</div>"""

        page = f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(sec["code"])}: {html.escape(sec["de_title"])} — WWV KI</title>
  <link rel="stylesheet" href="../style.css">
</head>
<body>
<div id="wrap" class="wrap">
  <header class="site-header">
    <div style="font-size:0.85rem;color:var(--muted);margin-bottom:0.3rem;">{html.escape(part["de_title"])} / {html.escape(part["en_title"])} &middot; {html.escape(sec["code"])}</div>
    <h1>{html.escape(sec["de_title"])}</h1>
    <p class="en-sub">{html.escape(sec["en_title"])}</p>
  </header>
  {nav_html}
  {body_html}
  {nav_html}
  <footer class="site-footer">
    Eigene Fassung des arbeitenden Bildnisses <em>Arthur Schopenhauer &middot; 8 of Cups &middot; Indolence</em> (Haus XV, Drew Arrowood). Kein Werk des historischen Arthur Schopenhauer (1788&ndash;1860).
  </footer>
</div>
<script>
function toggleLayout() {{
  document.getElementById("bilingual")?.classList.toggle("side-by-side");
  document.getElementById("wrap")?.classList.toggle("wide");
}}
</script>
</body>
</html>"""
        (CHAPTERS_DIR / f'{sec["slug"]}.html').write_text(page, encoding="utf-8")

    # Write index.html
    part_blocks = []
    for part in plan["parts"]:
        p_items = [x for x in flat if x["part"]["id"] == part["id"]]
        p_budget = sum(x["sec"]["budget_de"] for x in p_items)
        p_de = sum(x["de_wc"] for x in p_items)
        p_written = sum(1 for x in p_items if x["status"] == "written")
        rows = []
        for x in p_items:
            s = x["sec"]
            badge = f'<span class="badge badge-{x["status"]}">{x["status"]}</span>'
            wc_str = f'{x["de_wc"]:,} / {s["budget_de"]:,}' if x["status"] == "written" else f'0 / {s["budget_de"]:,}'
            en_str = f'{x["en_wc"]:,}' if x["status"] == "written" else "&mdash;"
            rows.append(f"""<tr>
  <td style="white-space:nowrap;"><strong>{html.escape(s["code"])}</strong></td>
  <td><a href="chapters/{s["slug"]}.html">{html.escape(s["de_title"])}</a><span class="toc-en">{html.escape(s["en_title"])}</span></td>
  <td>{badge}</td>
  <td class="num">{wc_str}</td>
  <td class="num">{en_str}</td>
</tr>""")
        part_blocks.append(f"""<section class="part-block">
  <h2>{html.escape(part["de_title"])} &mdash; {html.escape(part["en_title"])} <span style="font-size:0.85rem;color:var(--muted);font-weight:normal;">({p_written}/{len(p_items)} written &middot; {p_de:,} / {p_budget:,} DE words)</span></h2>
  <p class="part-sub">{html.escape(part["de_subtitle"])} / {html.escape(part["en_subtitle"])}</p>
  <table class="toc">
    <thead><tr><th>§</th><th>Kapitel / Chapter</th><th>Status</th><th class="num">DE / Budget</th><th class="num">EN</th></tr></thead>
    <tbody>{"".join(rows)}</tbody>
  </table>
</section>""")

    index_html = f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(plan["title_de"])}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
  <header class="site-header">
    <h1>{html.escape(plan["title_de"])}</h1>
    <p class="en-sub">{html.escape(plan["title_en"])}</p>
  </header>
  <div class="notice">
    <strong>Hinweis zur Urheberschaft / Authorship Notice:</strong> Eigene Fassung des arbeitenden Bildnisses <em>Arthur Schopenhauer &middot; 8 of Cups &middot; Indolence</em> in Drew Arrowoods Haus XV &mdash; kein Text des historischen Arthur Schopenhauer (1788&ndash;1860). Zuerst in Schopenhauers deutscher Prosa des 19. Jahrhunderts verfa&szlig;t, sodann vollst&auml;ndig ins moderne Englische &uuml;bertragen. Umfangsziel: Band I des Originals (218.197 deutsche W&ouml;rter ohne Seitenzahlen, ~219.500 Rohtokens).
  </div>
  <div class="progress-box">
    <strong>Fortschritt / Edition Progress ({pct:.1f}% of Bd. I target)</strong>
    <div class="progress-bar-bg"><div class="progress-bar-fill" style="width:{pct:.2f}%;"></div></div>
    <div class="stats-row">
      <span><strong>Chapters written:</strong> {written_count} / {len(flat)}</span>
      <span><strong>German written:</strong> {total_de:,} / {total_budget:,} words</span>
      <span><strong>English written:</strong> {total_en:,} words</span>
    </div>
  </div>
  {"".join(part_blocks)}
  <footer class="site-footer">
    Generated by <code>tools/build_site.py</code> from <code>tools/plan_data.json</code>, <code>de/</code>, and <code>en/</code>.
  </footer>
</div>
</body>
</html>"""
    (SITE_DIR / "index.html").write_text(index_html, encoding="utf-8")
    print(f"Built site/: {len(flat)} chapter pages ({written_count} written, {len(flat)-written_count} planned), DE={total_de:,}, EN={total_en:,}")

if __name__ == "__main__":
    main()
