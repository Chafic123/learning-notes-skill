#!/usr/bin/env python3
"""Render a learning-notes Markdown page into the OneNote-friendly HTML template.

Usage: python3 md_to_html.py <page.md> [<page.html>]

No dependencies. Handles the subset the page contract uses: headings, paragraphs,
bold / italic / inline code, links, lists (ul / ol), tables, fenced code blocks,
and two special blocks:
  > **Rule:** ...                      -> indigo callout (accent bar + soft background)
  **How we worked with the AI:** ...   -> green callout
"""
import html
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template.html"

# OneNote (desktop and web) drops <style> classes on paste and keeps inline styles,
# tables and cell shading. So every visual element carries its own inline style, and
# callouts are two-cell tables (a thin coloured cell = the accent bar).
FONT = "font-family:'Segoe UI',Calibri,Arial,sans-serif"
TEXT = "#1f2937"
MUTED = "#64748b"
BODY_CSS = f"{FONT};font-size:11pt;color:{TEXT};line-height:1.55"
P_CSS = f"{BODY_CSS};margin:4pt 0"
B_CSS = "color:#0f172a;font-weight:600"
LI_CSS = f"{BODY_CSS};margin:2pt 0"
H1_CSS = f"{FONT};font-size:22pt;font-weight:600;color:#0f172a;margin:0 0 2pt 0"
META_CSS = f"{FONT};font-size:9.5pt;color:{MUTED};margin:0 0 10pt 0"
H2_CELL = (f"{FONT};font-size:14pt;font-weight:600;color:#1e3a8a;"
           "border-bottom:2px solid #c7d2fe;padding:0 0 3pt 0")
H3_CSS = f"{FONT};font-size:12pt;font-weight:600;color:#0f172a;margin:14pt 0 3pt 0"
LABEL_CSS = f"{FONT};font-size:8.5pt;font-weight:600;color:#6366f1;letter-spacing:0.5pt"
CALLOUT = ('<table style="border-collapse:collapse;width:100%;margin:6pt 0"><tr>'
           '<td style="width:4px;background-color:{accent};padding:0"></td>'
           '<td style="background-color:{bg};padding:7pt 10pt;{text}">{body}</td></tr></table>')
RULE = {"accent": "#6366f1", "bg": "#f5f6ff"}
AI = {"accent": "#10b981", "bg": "#f0fdf7"}
CODE_CSS = ("background-color:#f8fafc;border:1px solid #e2e8f0;padding:8pt 10pt;"
            "font-family:Consolas,Menlo,monospace;font-size:9.5pt;color:#0f172a;line-height:1.45")
INLINE_CODE = "font-family:Consolas,Menlo,monospace;font-size:10pt;background-color:#f1f5f9;color:#0f172a"
TABLE_CSS = "border-collapse:collapse;width:100%;margin:6pt 0 10pt 0"
TH_CSS = (f"{FONT};font-size:10pt;font-weight:600;color:#334155;background-color:#f1f5f9;"
          "border:1px solid #e2e8f0;padding:5pt 8pt;text-align:left;vertical-align:top")
TD_CSS = f"{FONT};font-size:10pt;color:{TEXT};border:1px solid #e2e8f0;padding:5pt 8pt;vertical-align:top"


def callout(kind: dict, body: str) -> str:
    return CALLOUT.format(accent=kind["accent"], bg=kind["bg"], text=BODY_CSS, body=body)


def h2(text: str) -> str:
    return (f'<table style="border-collapse:collapse;width:100%;margin:20pt 0 6pt 0"><tr>'
            f'<td style="{H2_CELL}">{text}</td></tr></table>')


def inline(text: str) -> str:
    """Escape, then apply inline Markdown. Code spans are protected first."""
    codes = []

    def keep_code(m):
        codes.append(html.escape(m.group(1)))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", rf'<b style="{B_CSS}">\1</b>', text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: f'<code style="{INLINE_CODE}">{codes[int(m.group(1))]}</code>', text)


def render(md: str) -> tuple[str, str]:
    lines = md.splitlines()
    out, title, i, after_h1 = [], "Learning notes", 0, False
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            code = html.escape("\n".join(block)).replace("\n", "<br>")
            out.append(f'<table style="{TABLE_CSS}"><tr><td style="{CODE_CSS}">{code}</td></tr></table>')
            i += 1
            continue
        heading = re.match(r"^(#{1,3})\s+(.*)", stripped)
        if heading:
            level = len(heading.group(1))
            text = heading.group(2)
            if level == 1:
                text = text[:1].upper() + text[1:]
                title = text
                after_h1 = True
                out.append(f'<h1 style="{H1_CSS}">{inline(text)}</h1>')
            elif level == 2:
                out.append(h2(inline(text)))
            else:
                lesson = re.match(r"^(Lesson\s+\d+)\s*[:.]\s*(.*)", text)
                if lesson:
                    out.append(f'<p style="{LABEL_CSS};margin:16pt 0 0 0">{lesson.group(1).upper()}</p>')
                    text = lesson.group(2)
                out.append(f'<h3 style="{H3_CSS}">{inline(text)}</h3>')
            i += 1
            continue
        if stripped.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            table = [f'<table style="{TABLE_CSS}">']
            for n, cells in enumerate(rows):
                tag, css = ("th", TH_CSS) if n == 0 else ("td", TD_CSS)
                table.append("<tr>" + "".join(f'<{tag} style="{css}">{inline(c)}</{tag}>' for c in cells) + "</tr>")
            out.append("\n".join(table + ["</table>"]))
            continue
        if stripped.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(callout(RULE, inline(" ".join(quote))))
            continue
        bullet = re.match(r"^([-*]|\d+\.)\s+", stripped)
        if bullet:
            ordered = bullet.group(1)[0].isdigit()
            items = []
            while i < len(lines):
                m = re.match(r"^\s*([-*]|\d+\.)\s+(.*)", lines[i])
                if not m or m.group(1)[0].isdigit() != ordered:
                    break
                items.append(f'<li style="{LI_CSS}">{inline(m.group(2))}</li>')
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f'<{tag} style="margin:4pt 0 8pt 0">' + "".join(items) + f"</{tag}>")
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(
            r"^(#{1,3}\s|```|\||>|[-*]\s|\d+\.\s)", lines[i].strip()
        ):
            para.append(lines[i].strip())
            i += 1
        for p in para:
            if p.startswith("**How we worked with the AI"):
                out.append(callout(AI, inline(p)))
            elif after_h1:
                out.append(f'<p style="{META_CSS}">{inline(p)}</p>')
                after_h1 = False
            elif p.startswith("*") and p.endswith("*") and not p.startswith("**"):
                out.append(f'<p style="{META_CSS};margin-top:14pt">{inline(p)}</p>')
            else:
                out.append(f'<p style="{P_CSS}">{inline(p)}</p>')
    return title, "\n".join(out)


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: md_to_html.py <page.md> [<page.html>]")
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".html")
    title, body = render(src.read_text(encoding="utf-8"))
    template = TEMPLATE.read_text(encoding="utf-8")
    head = template.split("<body>")[0].replace("{{TITLE}}", html.escape(title))
    wrapper = f'<div style="{BODY_CSS};max-width:780px;margin:0 auto">'
    dst.write_text(f"{head}<body>\n{wrapper}\n{body}\n</div>\n</body>\n</html>\n", encoding="utf-8")
    print(dst)


if __name__ == "__main__":
    main()
