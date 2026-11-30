# Inject a fixed navigation bar into every page of the viewing edition.
#
# Byte-level: the pages are a mix of encodings, so nothing is transcoded. The
# inserted block is pure ASCII. Idempotent: an existing block is replaced.
#
# Three rows:
#   1  the splash page, the five nodes and the interchapter, current one marked
#   2  the pages of the node you are in, in Yergeau's order with his labels,
#      current page marked  (see nodepages.py)
#   3  the three things this edition added
#
# Two layout families in the deposit:
#   flow     (node 1, node 2, node 4, interchapter, splash) - body padding moves them
#   absolute (node 3, node 5) - every top-level div is position:absolute with a
#            top offset, so body padding does nothing; the inserted script adds
#            the bar's height to each one, once, storing the original in
#            data-vwe-top so a resize recomputes instead of accumulating.
import os, re, sys, csv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nodepages import NODE_PAGES, ORPHANS

ROOT = sys.argv[1]
DRY = "--write" not in sys.argv

BODY = re.compile(rb"<body\b[^>]*>", re.I)
BLOCK = re.compile(rb"<!--\s*VWE-NAV START\b.*?<!--\s*VWE-NAV END\s*-->\n?", re.S)
REFRESH = re.compile(rb"http-equiv\s*=\s*[\"']?refresh", re.I)

H = 118  # fallback bar height, used before the script runs

SPINE = [
    ("home", "index.html", "home", "splash page"),
    ("n1", "node1/entry_into_the_domain_of_symbols/introduction.html", "node 1", "entry into the domain of symbols"),
    ("n2", "node2/index.html", "node 2", "synaesthesia"),
    ("n3", "node3/index.html", "node 3", "audience, usability &amp; accessibility"),
    ("n4", "node4/index.html", "node 4", "autism 2.0"),
    ("ic", "interchapter/Site_2/___autism_2.0.html", "interchapter", "// autism 2.0"),
    ("n5", "node5/index.html", "node 5", "disabling composition"),
]
EXTRAS = [
    ("contents.pdf", "front matter + bibliography + appendices (PDF)"),
    ("videos.html", "all twelve videos"),
    ("node1/entry_into_the_domain_of_symbols/map.html", "node 1 site map"),
]

CSS = """
html body{padding-top:HHpx}
[id]{scroll-margin-top:HHpx}
#vwe-nav{position:fixed;top:0;left:0;right:0;z-index:2147483000;background:#232323;
 border-bottom:3px solid #8a8a8a;box-shadow:0 2px 6px rgba(0,0,0,.45);
 font:13px/1.35 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
 color:#e8e8e8;text-align:left;padding:7px 10px 6px;box-sizing:border-box}
#vwe-nav *{box-sizing:border-box;float:none}
#vwe-nav .vwe-row{display:-webkit-box;display:flex;-webkit-box-align:stretch;align-items:stretch;
 -ms-flex-wrap:wrap;flex-wrap:wrap}
#vwe-nav a.vwe-i,#vwe-nav span.vwe-i{display:block;padding:4px 10px 5px;margin:0 2px 2px 0;
 text-decoration:none;color:#e8e8e8;border-radius:3px;border:1px solid transparent;background:none}
#vwe-nav a.vwe-i:hover{background:#3d3d3d;border-color:#6f6f6f}
#vwe-nav a:focus{outline:3px solid #ffd54a;outline-offset:1px}
#vwe-nav .vwe-k{display:block;font-weight:700;letter-spacing:.02em;white-space:nowrap;font-size:13px}
#vwe-nav .vwe-n{display:block;font-size:11px;color:#b4b4b4;white-space:nowrap;font-weight:400}
#vwe-nav a.vwe-i:hover .vwe-n{color:#dcdcdc}
#vwe-nav span.vwe-i.vwe-here{background:#f2f2f2;color:#1a1a1a;border-color:#f2f2f2}
#vwe-nav span.vwe-i.vwe-here .vwe-n{color:#4a4a4a}
#vwe-nav .vwe-sep{border-left:1px solid #585858;margin:2px 8px 2px 6px;padding:0}
#vwe-nav .vwe-inside{margin-top:5px;padding-top:5px;border-top:1px solid #3a3a3a;
 display:-webkit-box;display:flex;-ms-flex-wrap:wrap;flex-wrap:wrap;
 -webkit-box-align:baseline;align-items:baseline}
#vwe-nav .vwe-cap{color:#9a9a9a;font-size:11px;text-transform:uppercase;letter-spacing:.06em;
 padding:2px 4px 2px 0;white-space:nowrap}
#vwe-nav a.vwe-p,#vwe-nav span.vwe-p{display:block;font-size:12px;padding:2px 7px 3px;
 margin:0 1px 2px 0;text-decoration:none;color:#d2d2d2;border-radius:3px;
 border:1px solid transparent;white-space:nowrap;background:none}
#vwe-nav a.vwe-p:hover{background:#3d3d3d;border-color:#6f6f6f;color:#fff}
#vwe-nav span.vwe-p.vwe-phere{background:#ffd54a;color:#1a1a1a;border-color:#ffd54a;font-weight:700}
#vwe-nav .vwe-gsep{border-left:1px solid #4a4a4a;margin:1px 7px 1px 5px;-ms-flex-item-align:stretch;
 align-self:stretch}
#vwe-nav .vwe-row2{margin-top:5px;padding-top:5px;border-top:1px solid #3a3a3a;font-size:12px}
#vwe-nav .vwe-row2 a{color:#cfcfcf;text-decoration:underline;margin-right:14px;background:none}
#vwe-nav .vwe-row2 a:hover{color:#fff}
#vwe-nav .vwe-tag{color:#8c8c8c;font-size:11px;font-style:italic}
#vwe-nav .vwe-skip{position:absolute;left:-9999px}
#vwe-nav .vwe-skip:focus{position:static;left:auto;display:inline-block;background:#ffd54a;
 color:#1a1a1a;padding:3px 8px;margin-bottom:4px;text-decoration:none;border-radius:3px}
@media print{#vwe-nav{display:none}html body{padding-top:0}}
"""
CSS = "".join(line.strip() for line in CSS.strip().splitlines()).replace("HHpx", str(H) + "px")

JS = """
(function(){var n=document.getElementById('vwe-nav');if(!n){return;}
function fit(){var h=n.offsetHeight,c=document.body.children,i,el,cs,b;
document.body.style.paddingTop=h+'px';
for(i=0;i!==c.length;i++){el=c[i];
if(el.id==='vwe-nav'||el.id==='vwe-content'){continue;}
cs=window.getComputedStyle(el);
if(cs.position!=='absolute'||cs.top==='auto'){continue;}
b=el.getAttribute('data-vwe-top');
if(b===null){b=String(parseFloat(cs.top)||0);el.setAttribute('data-vwe-top',b);}
el.style.top=(parseFloat(b)+h)+'px';}}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',fit);}else{fit();}
window.addEventListener('load',fit);window.addEventListener('resize',fit);})();
"""
JS = "".join(line.strip() for line in JS.strip().splitlines())


def section_of(rel):
    p = rel.replace("\\", "/")
    for key, pre in (("n1", "node1/"), ("n2", "node2/"), ("n3", "node3/"),
                     ("n4", "node4/"), ("n5", "node5/"), ("ic", "interchapter/")):
        if p.startswith(pre):
            return key
    if p == "index.html":
        return "home"
    return None


def inside_row(rel, here, up):
    """Row 2: the pages of the node this page belongs to."""
    groups = NODE_PAGES.get(here)
    if not groups:
        return ""
    out = []
    for gi, (caption, pages) in enumerate(groups):
        if gi:
            out.append('<span class="vwe-gsep"></span>')
        if caption:
            out.append('<span class="vwe-cap">%s</span>' % caption)
        for label, href in pages:
            if href == rel:
                out.append('<span class="vwe-p vwe-phere" aria-current="page">%s</span>' % label)
            else:
                out.append('<a class="vwe-p" href="%s%s">%s</a>' % (up, href, label))
    return '<div class="vwe-inside">%s</div>' % "".join(out)


def build(rel):
    up = "../" * rel.replace("\\", "/").count("/")
    here = section_of(rel)
    items = []
    for key, target, label, name in SPINE:
        if key == "n5":
            items.append('<span class="vwe-sep"></span>')
        if key == here:
            items.append('<span class="vwe-i vwe-here" aria-current="true">'
                         '<span class="vwe-k">%s</span><span class="vwe-n">%s</span></span>'
                         % (label, name))
        else:
            items.append('<a class="vwe-i" href="%s%s"><span class="vwe-k">%s</span>'
                         '<span class="vwe-n">%s</span></a>' % (up, target, label, name))
        if key == "home":
            items.append('<span class="vwe-sep"></span>')
    extras = "".join('<a href="%s%s">%s</a>' % (up, t, lab) for t, lab in EXTRAS)
    html = (
        '<!-- VWE-NAV START : added by the viewing edition, not part of the 2011 deposit -->'
        '<style type="text/css">%s</style>'
        '<nav id="vwe-nav" aria-label="Dissertation contents">'
        '<a class="vwe-skip" href="#vwe-content">skip to the page</a>'
        '<div class="vwe-row">%s</div>'
        '%s'
        '<div class="vwe-row2">%s<span class="vwe-tag">navigation added in this viewing edition</span></div>'
        '</nav><span id="vwe-content"></span><script type="text/javascript">%s</script>'
        '<!-- VWE-NAV END -->\n'
        % (CSS, "".join(items), inside_row(rel, here, up), extras, JS)
    )
    return html.encode("ascii")


# ---- checks on the data before anything is written -------------------------
problems = []
listed = {}
for key, groups in NODE_PAGES.items():
    for caption, pages in groups:
        for label, href in pages:
            if not os.path.exists(os.path.join(ROOT, href)):
                problems.append("listed page does not exist: " + href)
            if href in listed:
                problems.append("listed twice: " + href)
            listed[href] = key
            if section_of(href) != key:
                problems.append("listed under %s but lives in %s: %s"
                                % (key, section_of(href), href))

rows, stats = [], {}
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in (".git", "Scripts", "Templates")]
    for fn in sorted(filenames):
        if not fn.lower().endswith(".html"):
            continue
        full = os.path.join(dirpath, fn)
        rel = os.path.relpath(full, ROOT).replace("\\", "/")
        if "_files/" in rel or "_data/" in rel:
            reason = "skip: saved-webpage asset folder, not a page"
        else:
            raw = open(full, "rb").read()
            cut = raw.lower().find(b"</head>")
            head = raw[:cut + 7] if cut != -1 else raw[:800]
            if REFRESH.search(head):
                reason = "skip: meta-refresh redirect, no visible body"
            elif not BODY.search(raw):
                reason = "skip: no <body> tag"
            else:
                here = section_of(rel)
                if here in NODE_PAGES and rel not in listed and rel not in ORPHANS:
                    problems.append("page in %s is in no contents group and is not "
                                    "a known orphan: %s" % (here, rel))
                had = bool(BLOCK.search(raw))
                new = BLOCK.sub(b"", raw, count=1)
                m = BODY.search(new)
                new = new[:m.end()] + build(rel) + new[m.end():]
                if not DRY:
                    with open(full, "wb") as fh:
                        fh.write(new)
                reason = "replaced existing bar" if had else "bar added"
        rows.append((rel, section_of(rel) or "-",
                     "listed" if rel in listed else ("orphan, not listed" if rel in ORPHANS else "-"),
                     reason))
        stats[reason] = stats.get(reason, 0) + 1

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "navbar_report.csv")
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["FILE", "SECTION", "IN CONTENTS ROW", "ACTION"])
    w.writerows(rows)

print(("DRY RUN" if DRY else "WROTE") + "  html files seen: %d" % len(rows))
for k in sorted(stats):
    print("  %-48s %3d" % (k, stats[k]))
print("  %-48s %3d" % ("pages listed in a contents row", len(listed)))
print("  %-48s %3d" % ("orphans deliberately not listed", len(ORPHANS)))
print("problems: %d" % len(problems))
for p in problems:
    print("   ! " + p)
print("report: " + out)
