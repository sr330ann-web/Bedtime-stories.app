#!/usr/bin/env python3
import html
import re
import sys
from pathlib import Path

from svg_art import SVGS

ROOT = Path(__file__).parent
SRC = Path("/Users/didi/Downloads") / "\u665a\u5b89\u6545\u4e8b\u4e00\u5468\u5408\u96c6.md"
OUT = ROOT / "stories"
STORIES = []

PAGE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600&family=ZCOOL+KuaiLe&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: "Noto Serif SC", "PingFang SC", serif; background: #faf8f5; color: #3d3a36; min-height: 100vh; }
.page { max-width: 720px; margin: 0 auto; min-height: 100vh; display: flex; flex-direction: column; background: #fffcf8; box-shadow: 0 0 40px rgba(0,0,0,.06); }
.hero {
  background: linear-gradient(180deg, #faf6ef 0%, #fffdf9 100%);
  padding: 1rem 1.5rem 0;
  border-bottom: 1px dashed #e8dfd0;
}
.hero svg {
  width: 100%;
  height: auto;
  max-height: 300px;
  display: block;
  border-radius: 8px;
  border: 2px solid #e8dfd0;
  background: #fff8ee;
}
.meta { padding: 1.25rem 2rem 0.5rem; text-align: center; }
.day-tag { font-size: 0.75rem; letter-spacing: 0.12em; color: #8b7aa8; margin-bottom: 0.35rem; }
h1 { font-family: "ZCOOL KuaiLe", "Noto Serif SC", sans-serif; font-size: 1.65rem; font-weight: 400; color: #4a4063; line-height: 1.35; }
.story { flex: 1; padding: 1rem 2rem 1.5rem; font-size: 1.05rem; line-height: 2; }
.story p { margin-bottom: 0.65em; text-indent: 2em; }
.lesson { margin: 0 2rem 1.5rem; padding: 1rem 1.25rem; background: #f3eff8; border-radius: 12px; border-left: 4px solid #b8a9d4; font-size: 0.95rem; color: #5c5470; font-style: italic; }
.nav { display: flex; justify-content: space-between; align-items: center; padding: 1rem 1.5rem 1.5rem; border-top: 1px solid #eee8e0; font-size: 0.9rem; }
.nav a { color: #6b5b95; text-decoration: none; padding: 0.5rem 1rem; border-radius: 999px; background: #f5f0fa; }
.nav a:hover { background: #ebe4f5; }
.nav .num { color: #aaa; }
@media print { body { background: white; } .page { box-shadow: none; max-width: 100%; } .nav { display: none; } @page { margin: 1.5cm; } }
"""


def parse_stories(text: str):
    day = ""
    for block in re.split(r"\n---\n", text):
        block = block.strip()
        if not block:
            continue
        if block.startswith("*\u672c\u6545\u4e8b"):
            continue
        m_day = re.search(r"^## .+?\u00b7 (.+)$", block, re.M)
        if m_day:
            day = m_day.group(1).strip()
        m_title = re.search(r"^### (.+)$", block, re.M)
        if not m_title:
            continue
        title = re.sub(
            r"^[\U0001f300-\U0001faff\U00002600-\U000027bf]\s*", "", m_title.group(1)
        )
        if "\u6545\u4e8b" not in title:
            continue
        lines, lesson = [], ""
        for line in block.split("\n"):
            line = line.strip()
            if line.startswith(("### ", "## ", ">")):
                continue
            if line.startswith("*") and line.endswith("*") and len(line) > 2:
                lesson = line.strip("*")
            elif line:
                lines.append(line)
        if lines:
            STORIES.append({"day": day, "title": title, "body": lines, "lesson": lesson})


def render_story_page(i: int, s: dict, svg_html: str) -> str:
    n = i + 1
    prev_l = f"story-{n-1:02d}.html" if n > 1 else "../index.html"
    prev_t = "\u4e0a\u4e00\u7bc7" if n > 1 else "\u76ee\u5f55"
    next_l = f"story-{n+1:02d}.html" if n < len(STORIES) else "../index.html"
    next_t = "\u4e0b\u4e00\u7bc7" if n < len(STORIES) else "\u76ee\u5f55"
    paras = "".join(f"<p>{html.escape(line)}</p>" for line in s["body"])
    lesson_block = (
        f'<div class="lesson">{html.escape(s["lesson"])}</div>' if s["lesson"] else ""
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(s["title"])}</title>
  <style>{PAGE_CSS}</style>
</head>
<body>
  <article class="page">
    <div class="hero">{svg_html}</div>
    <header class="meta">
      <p class="day-tag">{html.escape(s["day"])}</p>
      <h1>{html.escape(s["title"])}</h1>
    </header>
    <div class="story">{paras}</div>
    {lesson_block}
    <nav class="nav">
      <a href="{prev_l}">\u2190 {prev_t}</a>
      <span class="num">{n} / {len(STORIES)}</span>
      <a href="{next_l}">{next_t} \u2192</a>
    </nav>
  </article>
</body>
</html>"""


def render_index():
    cards = []
    for i, s in enumerate(STORIES):
        n = i + 1
        thumb = SVGS[i]() if i < len(SVGS) else SVGS[0]()
        cards.append(
            f'<a class="card" href="stories/story-{n:02d}.html">'
            f'<div class="thumb-wrap">{thumb}</div>'
            f'<div class="card-body"><span class="card-day">{html.escape(s["day"])}</span>'
            f"<h2>{html.escape(s['title'])}</h2></div></a>"
        )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>\u665a\u5b89\u6545\u4e8b\u4e00\u5468\u5408\u96c6</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600&family=ZCOOL+KuaiLe&display=swap');
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: "Noto Serif SC", serif; background: #1a1628; color: #f5f0ff; padding: 2rem 1rem 3rem; }}
    header {{ text-align: center; max-width: 640px; margin: 0 auto 2.5rem; }}
    h1 {{ font-family: "ZCOOL KuaiLe", sans-serif; font-size: 2rem; font-weight: 400; margin-bottom: 0.5rem; }}
    .sub {{ color: #b8aed4; font-size: 0.95rem; line-height: 1.6; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 1.25rem; max-width: 1100px; margin: 0 auto; }}
    .card {{ display: block; text-decoration: none; color: inherit; background: #252038; border-radius: 16px; overflow: hidden; transition: transform 0.2s; }}
    .card:hover {{ transform: translateY(-4px); box-shadow: 0 12px 32px rgba(0,0,0,.35); }}
    .thumb-wrap {{ background: #fff8ee; line-height: 0; border-bottom: 1px dashed #3d342822; }}
    .thumb-wrap svg {{ width: 100%; height: 150px; }}
    .card-body {{ padding: 1rem 1.1rem 1.2rem; }}
    .card-day {{ font-size: 0.7rem; color: #9b8fb8; }}
    .card h2 {{ font-family: "ZCOOL KuaiLe", sans-serif; font-size: 1.1rem; font-weight: 400; margin-top: 0.35rem; color: #e8e0f5; }}
  </style>
</head>
<body>
  <header>
    <h1>\u665a\u5b89\u6545\u4e8b\u4e00\u5468\u5408\u96c6</h1>
    <p class="sub">\u4e13\u4e3a 2 \u5c81\u5c0f\u5b9d\u8d1d\u5b9a\u5236 \u00b7 21 \u4e2a\u6545\u4e8b\uff0c\u6bcf\u4e2a\u6545\u4e8b\u5355\u72ec\u4e00\u9875\uff0c\u914d\u6709\u63d2\u753b\u3002</p>
  </header>
  <div class="grid">{"".join(cards)}</div>
</body>
</html>"""


def main():
    text = SRC.read_text(encoding="utf-8")
    parse_stories(text)
    if len(STORIES) != 21:
        print(f"Warning: expected 21 stories, got {len(STORIES)}", file=sys.stderr)
    OUT.mkdir(parents=True, exist_ok=True)
    for i, s in enumerate(STORIES):
        svg = SVGS[i]() if i < len(SVGS) else SVGS[0]()
        (OUT / f"story-{i+1:02d}.html").write_text(
            render_story_page(i, s, svg), encoding="utf-8"
        )
    (ROOT / "index.html").write_text(render_index(), encoding="utf-8")
    print(f"Built {len(STORIES)} pages at {ROOT}")


if __name__ == "__main__":
    main()
