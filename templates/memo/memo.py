#!/usr/bin/env python3
"""Turn a Markdown file into a CPUF-branded memo PDF.

    python3 templates/memo/memo.py my-memo.md --style letterhead

Styles: letterhead, block, classic. Needs Python 3.8+ and Google Chrome (or set CHROME to a Chromium path).
"""
import argparse, html, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
LOGOS = KIT / "logos/02 Horizontal Logo/01 Digital"
ORG = "Center for Philadelphia’s Urban Future"
CSS = Path(__file__).with_name("memo.css")
STYLES = ("letterhead", "block", "classic")


def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(((?:https?|mailto):[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    return re.sub(r"\b(\d{4}–\d{2,4})\b(?![^<]*>)", r'<span class="nb">\1</span>', s)


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def items(lines, marker):
    out = []
    for line in lines:
        if m := re.match(marker, line):
            out.append(line[m.end():])
        else:
            out[-1] += " " + line.strip()
    return "".join(f"<li>{inline(i)}</li>" for i in out)


def table(rows):
    head, body = cells(rows[0]), [cells(r) for r in rows[2:]]
    th = "".join(f'<th scope="col">{inline(c)}</th>' if c else "<td></td>" for c in head)
    tr = "".join(f'<tr><th scope="row">{inline(r[0])}</th>' + "".join(f"<td>{inline(c)}</td>" for c in r[1:]) + "</tr>" for r in body)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>"


def body(md):
    out = []
    md = re.sub(r"(?m)^(#{2,3} .+)$", r"\n\1\n", md)
    for block in re.split(r"\n\s*\n", md.strip()):
        lines = block.strip("\n").split("\n")
        first = lines[0]
        if m := re.match(r"(#{2,3}) (.+)", first):
            n = len(m[1])
            out.append(f"<h{n}>{inline(m[2])}</h{n}>")
        elif first.startswith("|") and len(lines) > 1 and re.fullmatch(r"[|\s:-]+", lines[1]):
            out.append(table(lines))
        elif re.match(r"[-*] ", first):
            out.append(f"<ul>{items(lines, r'[-*] ')}</ul>")
        elif re.match(r"\d+\. ", first):
            out.append(f"<ol>{items(lines, r'[0-9]+[.] ')}</ol>")
        else:
            cls = ' class="source"' if first.startswith("Source:") else ""
            out.append(f"<p{cls}>{inline(' '.join(lines))}</p>")
    return "\n".join(out)


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        sys.exit("The file must start with a --- block giving title, to, from and date. See example.md.")
    meta = {k.strip().lower(): v.strip() for k, v in (l.split(":", 1) for l in m[1].splitlines() if ":" in l)}
    missing = [k for k in ("title", "to", "from", "date") if not meta.get(k)]
    if missing:
        sys.exit("Missing at the top of the file: " + ", ".join(missing))
    return meta, m[2]


def page(text, style):
    meta, md = parse(text)
    # House rule: full-color logo on white, one-color white on mulberry.
    art = "02 White/CPUF_Horizontal_WhiteFill.svg" if style == "block" else "01 Full-Colour/CPUF_Horizontal_Color.svg"
    logo = f'<img class="logo" alt="{ORG}" src="{(LOGOS / art).as_uri()}">'
    h1 = f"<h1>{inline(meta['title'])}</h1>"
    who = "<dl>" + "".join(f"<div><dt>{k.title()}</dt><dd>{inline(meta[k])}</dd></div>" for k in ("to", "from", "date")) + "</dl>"
    top = {
        "letterhead": f"<header>{logo}</header>{h1}{who}",
        "block": f"<header>{logo}{h1}</header>{who}",
        "classic": f'<header><div class="label">Memo</div>{logo}</header>{who}{h1}',
    }[style]
    css = CSS.read_text(encoding="utf-8").replace("{{FONTS}}", (KIT / "fonts").as_uri())
    if style == "block":  # the color runs to the page edges, so the side margins move into the body
        css += "\n@page{margin-left:0;margin-right:0;@bottom-left{padding-left:.85in}@bottom-right{padding-right:.85in}}@page:first{margin-top:0}"
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(meta["title"])}</title>'
            f'<style>{css}</style></head><body class="{style}">{top}\n{body(md)}</body></html>')


def chrome():
    for c in (os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        if c and (found := shutil.which(c)):
            return found
    sys.exit("Google Chrome was not found. Install it, or set CHROME to a Chromium program.")


def main():
    ap = argparse.ArgumentParser(description="Turn a Markdown file into a CPUF-branded memo PDF.")
    ap.add_argument("file", type=Path)
    ap.add_argument("--style", choices=STYLES, default="letterhead")
    ap.add_argument("-o", "--out", type=Path, help="PDF to write (default: next to the Markdown file)")
    a = ap.parse_args()
    out = (a.out or a.file.with_suffix(".pdf")).resolve()
    doc = page(a.file.read_text(encoding="utf-8"), a.style)
    with tempfile.TemporaryDirectory() as tmp:
        src, pdf = Path(tmp) / "memo.html", Path(tmp) / "memo.pdf"
        src.write_text(doc, encoding="utf-8")
        run = subprocess.run([chrome(), "--headless=new", f"--user-data-dir={tmp}/profile", "--no-first-run",
                              "--allow-file-access-from-files", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                              f"--print-to-pdf={pdf}", src.as_uri()], capture_output=True, text=True, timeout=90)
        if not pdf.exists():
            sys.exit("Chrome did not make the PDF.\n" + run.stderr[-800:])
        shutil.copyfile(pdf, out)
    print(out)


if __name__ == "__main__":
    main()
