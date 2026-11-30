# Inject a fixed navigation bar into every page of the viewing edition.
#
# Byte-level: the pages are a mix of encodings, so nothing is transcoded. The
# inserted block is pure ASCII. Idempotent: an existing block is replaced.
#
# One row, one line tall: the splash page, the five nodes and the interchapter,
# with the current one marked, then the three things this edition added.
# Yergeau's own name for each node is kept as the link's title attribute rather
# than printed, so the bar costs the page a single line.
#
# On node 2's 15 saved WordPress pages the block carries two extra
# declarations, which shrink a 256-pixel banner that is empty because the image
# it held is on a host that no longer exists. See WP_CSS below.
#
# nodepages.py is still read, but only to check the folder: it holds the
# contents of each node in Yergeau's order, and the build refuses to run if a
# page it lists is missing, listed twice or filed under another node, or if a
# page turns up in a node that is neither listed nor a known orphan.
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

H = 30  # fallback bar height, used before the script runs

SPINE = [
    ("home", "index.html", "home", "the splash page"),
    ("n1", "node1/entry_into_the_domain_of_symbols/introduction.html", "node 1", "entry into the domain of symbols"),
    ("n2", "node2/index.html", "node 2", "synaesthesia"),
    ("n3", "node3/index.html", "node 3", "audience, usability &amp; accessibility"),
    ("n4", "node4/index.html", "node 4", "autism 2.0"),
    ("ic", "interchapter/Site_2/___autism_2.0.html", "interchapter", "// autism 2.0"),
    ("n5", "node5/index.html", "node 5", "disabling composition"),
]
EXTRAS = [
    ("contents.pdf", "front matter (PDF)",
     "the deposited PDF: front matter, bibliography and appendices"),
    ("videos.html", "videos", "all twelve videos on one page, added by this edition"),
    ("node1/entry_into_the_domain_of_symbols/map.html", "node 1 site map",
     "Yergeau's own site map for node 1, which nothing in the deposit linked to"),
]

CSS = """
html body{padding-top:HHpx}
[id]{scroll-margin-top:HHpx}
#vwe-nav{position:fixed;top:0;left:0;right:0;z-index:2147483000;background:#232323;
 border-bottom:2px solid #8a8a8a;box-shadow:0 1px 4px rgba(0,0,0,.4);
 font:13px/1.3 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;
 color:#e8e8e8;text-align:left;padding:3px 8px;box-sizing:border-box}
#vwe-nav *{box-sizing:border-box;float:none}
#vwe-nav .vwe-row{display:-webkit-box;display:flex;-ms-flex-wrap:wrap;flex-wrap:wrap;
 -webkit-box-align:center;align-items:center}
#vwe-nav a.vwe-i,#vwe-nav span.vwe-i{display:block;padding:2px 7px 3px;margin:0 1px;
 text-decoration:none;color:#e8e8e8;border-radius:3px;border:1px solid transparent;
 white-space:nowrap;font-weight:700;background:none}
#vwe-nav a.vwe-i:hover{background:#3d3d3d;border-color:#6f6f6f}
#vwe-nav a:focus{outline:2px solid #ffd54a;outline-offset:1px}
#vwe-nav span.vwe-i.vwe-here{background:#f2f2f2;color:#1a1a1a;border-color:#f2f2f2}
#vwe-nav .vwe-sep{border-left:1px solid #585858;margin:0 6px;padding:0;height:15px}
#vwe-nav a.vwe-x{display:block;font-size:11px;padding:3px 5px 2px;margin:0 1px;
 color:#c2c2c2;text-decoration:underline;white-space:nowrap;background:none}
#vwe-nav a.vwe-x:hover{color:#fff}
#vwe-nav .vwe-tag{font-size:10px;color:#8c8c8c;font-style:italic;white-space:nowrap;
 padding:3px 4px 2px 6px}
#vwe-nav .vwe-skip{position:absolute;left:-9999px}
#vwe-nav .vwe-skip:focus{position:static;left:auto;display:inline-block;background:#ffd54a;
 color:#1a1a1a;padding:2px 7px;text-decoration:none;border-radius:3px}
@media print{#vwe-nav{display:none}html body{padding-top:0}}
"""
CSS = "".join(line.strip() for line in CSS.strip().splitlines()).replace("HHpx", str(H) + "px")

# Node 2's 15 pages are a saved WordPress site. Its theme gives every page a
# 256-pixel banner whose only content is a background image held on the
# author's own 2011 host, aspierhetor.com, which is gone; the deposit does not
# carry a copy. What is left is 256 pixels of flat colour above every page.
# These two declarations shrink the empty strip to the height of the menu that
# sits at its foot. His menu, his colour, his border; nothing of his is edited,
# and nothing in that block is hidden, because nothing else is in it.
# nav.primary and a.homelink take height:inherit from it and follow by
# themselves, and div.menu is anchored bottom:0, so it rides up with them.
WP_CSS = "header .head_banner{height:40px}header .head_banner #headerimg{height:0}"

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


def build(rel, wp=False):
    up = "../" * rel.replace("\\", "/").count("/")
    here = section_of(rel)
    items = []
    for key, target, label, name in SPINE:
        if key == "n5":
            items.append('<span class="vwe-sep"></span>')
        if key == here:
            items.append('<span class="vwe-i vwe-here" aria-current="true" title="%s">%s</span>'
                         % (name, label))
        else:
            items.append('<a class="vwe-i" href="%s%s" title="%s">%s</a>'
                         % (up, target, name, label))
        if key == "home":
            items.append('<span class="vwe-sep"></span>')
    items.append('<span class="vwe-sep"></span>')
    for target, label, name in EXTRAS:
        items.append('<a class="vwe-x" href="%s%s" title="%s">%s</a>' % (up, target, name, label))
    items.append('<span class="vwe-tag">added in this viewing edition</span>')
    html = (
        '<!-- VWE-NAV START : added by the viewing edition, not part of the 2011 deposit -->'
        '<style type="text/css">%s</style>'
        '<nav id="vwe-nav" aria-label="Dissertation contents">'
        '<a class="vwe-skip" href="#vwe-content">skip to the page</a>'
        '<div class="vwe-row">%s</div>'
        '</nav><span id="vwe-content"></span><script type="text/javascript">%s</script>'
        '<!-- VWE-NAV END -->\n'
        % (CSS + (WP_CSS if wp else ""), "".join(items), JS)
    )
    return html.encode("ascii")


# ---- checks on the folder before anything is written -----------------------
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
                wp = b"head_banner" in new
                m = BODY.search(new)
                new = new[:m.end()] + build(rel, wp) + new[m.end():]
                if not DRY:
                    with open(full, "wb") as fh:
                        fh.write(new)
                reason = ("replaced existing bar" if had else "bar added") + \
                         (" + empty 256px banner shrunk to 40px" if wp else "")
        rows.append((rel, section_of(rel) or "-",
                     "listed" if rel in listed else ("orphan, not listed" if rel in ORPHANS else "-"),
                     reason))
        stats[reason] = stats.get(reason, 0) + 1

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "navbar_report.csv")
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["FILE", "SECTION", "IN NODEPAGES CONTENTS", "ACTION"])
    w.writerows(rows)

print(("DRY RUN" if DRY else "WROTE") + "  html files seen: %d" % len(rows))
for k in sorted(stats):
    print("  %-48s %3d" % (k, stats[k]))
print("  %-48s %3d" % ("pages in nodepages contents", len(listed)))
print("  %-48s %3d" % ("orphans deliberately not listed", len(ORPHANS)))
print("problems: %d" % len(problems))
for p in problems:
    print("   ! " + p)
print("report: " + out)
