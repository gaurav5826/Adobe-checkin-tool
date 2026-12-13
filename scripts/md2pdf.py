#!/usr/bin/env python3
"""Render a Markdown file to styled HTML and PDF.

Usage:  python3 md2pdf.py <file.md> [font_px=11]

Supports headings (#-####), paragraphs (wrapped lines are joined), bullet and
numbered lists (nested by indentation), blockquotes, pipe tables, horizontal
rules, links, **bold**, *italic*, `code`.
Produces <file>.html always; produces <file>.pdf if a Chromium-based browser is
found (Chrome / Chromium / Edge / Brave on macOS, Linux, or Windows). If none is
found it leaves the HTML and tells you how to print it.
"""
import html, re, sys, os, subprocess, shutil
from pathlib import Path

LIST_RE = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')
TABLE_SEP_RE = re.compile(r'^\s*\|?[\s:|-]+\|?\s*$')


def esc(s):
    codes = []

    def stash(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    s = re.sub(r'`([^`]+)`', stash, s)
    s = html.escape(s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: '<a href="%s">%s</a>' % (m.group(2), m.group(1)), s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', r'<em>\1</em>', s)
    return re.sub(r'\x00(\d+)\x00', lambda m: '<code>%s</code>' % html.escape(codes[int(m.group(1))]), s)


def split_row(line):
    return [c.strip() for c in re.split(r'(?<!\\)\|', line.strip().strip("|"))]


def md_to_html_body(md):
    lines = md.replace("\r\n", "\n").split("\n")
    out = []
    para = []
    lists = []  # stack of (indent, tag)
    i = 0

    def flush_para():
        if para:
            out.append("<p>" + esc(" ".join(para)) + "</p>")
            para.clear()

    def close_lists(to_indent=-1):
        while lists and lists[-1][0] > to_indent:
            out.append("</li></%s>" % lists.pop()[1])

    def close_all():
        flush_para()
        close_lists()

    while i < len(lines):
        ln = lines[i]
        st = ln.strip()

        if st.startswith("|") and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1]) and "-" in lines[i + 1]:
            close_all()
            out.append('<table><thead><tr>' + ''.join('<th>%s</th>' % esc(c) for c in split_row(st)) + '</tr></thead><tbody>')
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                out.append('<tr>' + ''.join('<td>%s</td>' % esc(c) for c in split_row(lines[i])) + '</tr>')
                i += 1
            out.append('</tbody></table>')
            continue

        if st in ("---", "***", "___"):
            close_all()
            out.append("<hr>")
            i += 1
            continue

        m = LIST_RE.match(ln)
        if m:
            flush_para()
            indent = len(m.group(1).expandtabs(4))
            tag = "ol" if m.group(2)[0].isdigit() else "ul"
            if lists and indent > lists[-1][0]:
                out.append("<%s>" % tag)
                lists.append((indent, tag))
            else:
                close_lists(indent)
                if lists and lists[-1][0] == indent and lists[-1][1] == tag:
                    out.append("</li>")
                else:
                    close_lists(indent - 1)
                    out.append("<%s>" % tag)
                    lists.append((indent, tag))
            out.append("<li>" + esc(m.group(3)))
            i += 1
            continue

        if lists and st and ln[:1].isspace():
            out.append(" " + esc(st))  # continuation of the current list item
            i += 1
            continue

        h = re.match(r'^(#{1,4})\s+(.*)$', st)
        if h:
            close_all()
            n = len(h.group(1))
            out.append("<h%d>%s</h%d>" % (n, esc(h.group(2)), n))
        elif st.startswith(">"):
            close_all()
            quotes = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q = lines[i].strip()[1:].strip()
                if q:
                    quotes.append("<p>" + esc(q) + "</p>")
                i += 1
            out.append("<blockquote>" + "".join(quotes) + "</blockquote>")
            continue
        elif st == "":
            close_all()
        else:
            close_lists()
            para.append(st)
        i += 1
    close_all()
    return "\n".join(out)


def find_browser():
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    ]
    for env in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(env)
        if base:
            candidates += [
                os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"),
                os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"),
                os.path.join(base, "BraveSoftware", "Brave-Browser", "Application", "brave.exe"),
            ]
    for p in candidates:
        if os.path.exists(p):
            return p
    for c in ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser", "chrome", "msedge"]:
        w = shutil.which(c)
        if w:
            return w
    return None


def render_pdf(browser, html_path, pdf_path):
    for flag in ("--headless=new", "--headless"):
        try:
            subprocess.run(
                [browser, flag, "--disable-gpu", "--no-pdf-header-footer",
                 "--print-to-pdf=" + os.path.abspath(pdf_path), Path(html_path).resolve().as_uri()],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60,
            )
        except Exception:
            continue
        if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0:
            return True
    return False


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: md2pdf.py <file.md> [font_px=11]")
    src = sys.argv[1]
    fontpx = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    base = src.rsplit(".", 1)[0]
    html_path, pdf_path = base + ".html", base + ".pdf"

    with open(src, encoding="utf-8") as f:
        body = md_to_html_body(f.read())
    doc = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{{font-family:-apple-system,Helvetica,Arial,sans-serif;font-size:{f}px;line-height:1.4;color:#1a1a1a;margin:34px;}}
h1{{font-size:17px;color:#d1410c;margin-bottom:2px;}} h2{{font-size:12.5px;margin-top:14px;border-bottom:1px solid #ddd;padding-bottom:2px;}}
h3,h4{{font-size:11.5px;margin:10px 0 2px;}}
strong{{color:#000;}} em{{color:#555;}} code{{background:#f4f4f4;padding:0 2px;border-radius:2px;font-size:{c}px;}}
ul,ol{{margin:3px 0 6px 0;padding-left:16px;}} li{{margin:2px 0;}} p{{margin:4px 0;}} hr{{border:none;border-top:1px solid #ccc;margin:10px 0;}}
blockquote{{margin:6px 0;padding:2px 10px;border-left:3px solid #ddd;color:#333;}}
a{{color:#1473e6;text-decoration:none;}}
table{{border-collapse:collapse;width:100%;margin:5px 0 10px;font-size:{c}px;}}
th{{background:#f4f4f4;text-align:left;padding:4px 7px;border:1px solid #ddd;}}
td{{padding:4px 7px;border:1px solid #e2e2e2;vertical-align:top;}}
td:first-child{{font-weight:600;}}
</style></head><body>{b}</body></html>""".format(f=fontpx, c=fontpx - 1, b=body)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(doc)

    # Remove any previous PDF so a failed render can't be mistaken for a fresh one.
    if os.path.exists(pdf_path):
        os.remove(pdf_path)
    browser = find_browser()
    if browser and render_pdf(browser, html_path, pdf_path):
        print("wrote:", html_path, "and", pdf_path)
    else:
        print("wrote:", html_path)
        print("  (no PDF — no Chromium-based browser found or rendering failed; open the .html and use Print > Save as PDF)")


if __name__ == "__main__":
    main()
