# Disabling Composition (Yergeau 2011), a viewing edition

A playable copy of M. Remi Yergeau's 2011 doctoral dissertation, *Disabling Composition: Toward a
21st-Century, Synaesthetic Theory of Writing*, which was written as a website and can no longer be
read as one without repair.

**Not my work.** The dissertation is Yergeau's. This repository changes nothing about the argument
and adds no commentary to it. What it does is make the thing open and play in a browser made after
2020. Everything I changed is listed below, line by line.

## The work

| | |
|---|---|
| Author | Yergeau |
| Title | *Disabling Composition: Toward a 21st-Century, Synaesthetic Theory of Writing* |
| Degree | Doctor of Philosophy, English, The Ohio State University, 2011 |
| Advisors | Brenda Brueggemann and Cynthia Selfe, with H. Lewis Ulman |
| Source | OhioLINK ETD Center, accession `osu1306418814`, supplemental file `osu1306418814.zip`, 161.94 MB |
| Permalink | http://rave.ohiolink.edu/etdc/view?acc_num=osu1306418814 |
| Extent | 114 HTML pages, about 56,000 words, 12 videos |

A note on the name: the 2011 deposit is filed under an earlier first name, which is how OhioLINK
and the pages themselves print it. Yergeau publishes now as M. Remi Yergeau and uses they/them, so
cite as Yergeau.

## Why the repair was needed

The dissertation is a born-digital webtext. Its own Instructions page says so and tells the reader
to unzip it and open `index.html`; the chapters are called nodes, and it can be read "linearly or
rhizomatically". Three things had stopped working.

1. **The videos.** All twelve are Flash: each page embeds a `.swf` player that loads a `.flv`.
   No browser has run Flash since 2020, so those pages showed an empty box reading
   "Couldn't load plugin". Node 4's argument runs partly through video of three autistic writers
   speaking, so this was not a cosmetic loss.
2. **Three links** on one page pointed at `file:///Users/.../Sites/dissertation/...`, the author's
   own machine in 2011. They resolve for nobody.
3. **The PDF in the repository** that ProQuest and OhioLINK serve as "the dissertation" is 38
   pages of front matter, abstract, bibliography and appendices. It contains no chapter at all.
   It is kept here as `contents.pdf`, which is what the splash page calls it.

## What I changed, exactly

| change | extent |
|---|---|
| Replaced the Flash embed with an HTML5 `<video>` | **12 videos across 13 pages** |
| Converted `.flv` to `.mp4` | 12 files, in `video/` |
| Repaired links to the author's own machine | 3 links, in `node5/pages/shiny.html` |
| Added a page listing every video | `videos.html` |
| Added one line to the splash page, linking to it | `index.html` |
| Added a page at the end of node 5 for the three unplaced videos | `node5/pages/unplaced.html` |
| Added one navigation item pointing at it | the 7 node 5 pages |
| Added a link to node 1's own site map, which nothing linked to | the 23 node 1 pages with a footer row |
| Added a one-line navigation bar to the top of every page | **112 pages** |
| Shrank an empty 256-pixel banner to 40 | the **15 node 2 pages** |
| Added this README | |

**Nothing else is touched.** No text was edited, no page was reorganised, no link other than those
three was changed, and every `.swf` player is kept in place beside its page so the original
construction is still legible.

### The navigation bar

Every page of the deposit carries its own node's internal menu, and nothing else. There is no way
to get from node 2 to node 4 without going back to the splash page, and **the interchapter is
reachable from node 4 alone**: the splash page never links to it, so a reader who enters at
node 1, 2, 3 or 5 has no sign that it exists. Reading the dissertation in the order it invites,
"linearly or rhizomatically", meant losing your place constantly.

The bar fixed to the top of every page is one line, 32 pixels tall. It holds the splash page, the
five nodes and the interchapter, each marked when you are in it, then the three things this
edition added: the front matter PDF, the page of all twelve videos, and node 1's site map. Hovering
a node gives Yergeau's own name for it. It carries the words "added in this viewing edition" so
that nothing in it can be mistaken for his.

It lists nodes and not pages, because each of his pages already carries his menu for its own node.
A first version listed the pages too, and at three lines deep it took too much of the screen.

`nodepages.py` keeps the contents of every node, in Yergeau's order and under the anchor text he
wrote, page by page with its source. Nothing in it is printed any more, but `build-navbar.py`
still reads it to check the folder, and it is the record of three places where his own materials
disagree about order. Node 1's site map, the page whose job is to state the node's contents, runs
Introduction, Design, Axiology; the navigation bar on each of its pages runs Introduction,
Axiology, Design. Node 5's menu appears on six of its seven pages without "profession", which only
`prof.html` lists, after classroom. In the interchapter, the four section images caption
`spectrumizing.html` as "spectrumizing" while the navigation bar captions the same page
"composing". The file states each and settles none.

The bar is one self-contained block inserted immediately after each page's `<body>` tag, holding its
own styles and nothing shared, so no stylesheet of Yergeau's is edited and the pages
still work opened straight from disk. Cut that block out and all 112 pages are byte-for-byte the
file that was deposited. The block is pure ASCII, which matters because the deposit mixes
character encodings and nothing here re-encodes a page.

Two layout families needed different handling, and the block carries a short script that tells
them apart at load. Node 1, node 2, node 4, the interchapter and the splash page lay out in normal
flow, so a top padding on `body` moves the page down clear of the bar. Node 3 and node 5 position
every top-level division absolutely, which ignores padding entirely; for those the script adds the
bar's height to each one, keeping the original value so that resizing the window recomputes rather
than accumulates. Without JavaScript the first kind still reads correctly and the second kind
loses about 90 pixels at the top of the page.

`build-navbar.py` writes the bar. Running it again over this folder replaces the block it finds
rather than adding a second one, and it refuses to run if any page `nodepages.py` lists is
missing, listed twice or filed under the wrong node, or if a page turns up in a node that is
neither in that file nor one of the eight known orphans.

### The empty banner on node 2

Node 2 is not an iWeb site like the other nodes. It is a saved WordPress site, running a theme
called nanoplex, and its theme gives every one of its 15 pages a 256-pixel banner across the top.
The only thing in that banner is a background image, and the image is not in the deposit: the
stylesheet asks for it at `http://aspierhetor.com/dissertation/node2/wp-content/themes/nanoplex/
images/default_header.png`, the author's own 2011 host, which no longer answers. What is left is
256 pixels of flat blue-grey above every page of the node, and the page's first line of text
starting 409 pixels down.

Two declarations in the inserted block bring that strip down to 40 pixels, the height of the menu
that sits at its foot:

```css
header .head_banner{height:40px}
header .head_banner #headerimg{height:0}
```

Nothing is hidden by this, because there is nothing else in the block: his menu, his colour and
his border stay as they are, and the text now begins 193 pixels down. It is the only place where
this edition overrides a rule of Yergeau's rather than leaving his stylesheets alone, and it is
done from the inserted block, so his files are still untouched and cutting the block out restores
the 256 pixels. The 97 pages outside node 2 do not carry these two lines at all.

The image itself may survive in a web archive. Recovering it and pointing the stylesheet at a
local copy would be the better repair, and would make this override unnecessary.

### How the videos were matched to their players

Not by the filenames matching. Each `.swf` was decompressed and read, and the `.flv` filename
inside it is what determined the pairing. That matters in two places: `aut_online.swf` plays
`autisticsonline.flv`, which the names do not suggest, and three players turned out to be embedded
on no page at all.

### The conversions

Seven of the twelve already carried H.264 video and were repackaged into MP4 without re-encoding,
so those are the original bitstream. Five were VP6, which nothing plays now, and were re-encoded to
H.264 at CRF 18. Those five are one generation from the original. The `.flv` files themselves are
**not** in this repository, to keep it under 200 MB; they are in the OhioLINK zip, which is the
file of record.

### What is still broken, and cannot be fixed this way

`node2/pages/cover.html` embedded `synaesthesia-intro.swf`, which is a Flash animation with no
video track, so there is nothing to convert. That page now carries a visible note where the
animation stood. The `.swf` is still in the repository.

Node 2 still carries 31 anchors pointing at `http://aspierhetor.com/dissertation/node2/...`, the
author's own 2011 host, which is gone. Most are WordPress permalinks on the page's own title, so
following one from a working copy of the node lands on the page you are already reading. They are
left as they are: unlike the three links to the author's Mac, which had an obvious local target,
each of these would have to be matched to a file in the deposit by hand, and a wrong match would
put words of his under the wrong heading.

`node2/pages/positionality_files/` holds a saved copy of a YouTube page from 2011. It was a saved
web page even in the original deposit, and it does not play.

Three videos, `shiny`, `triangle` and `autism20`, have a Flash player in the archive but are
embedded on no page. Whether they were cut, or were reached by a route not present in the deposit,
or were linked from inside another Flash movie, is not decidable from what was deposited.

They are now collected at `node5/pages/unplaced.html`, at the end of the concluding node, with a
note saying plainly that the page is an addition and that Yergeau did not put them there. They are
not inserted into any of Yergeau's own pages, because that would claim a placement the evidence
does not support. They are also on `videos.html`.

## What else nothing links to

The whole deposit was checked by building a link graph over all 116 pages, following `href`, `src`,
meta-refresh redirects and the Flash `src` argument. Besides the three videos, eight pages have
nothing pointing at them. Only one was worth repairing.

| page | words | what it is | done |
|---|---|---|---|
| `node1/.../map.html` | 79 | **node 1's own site map**, every page of the node listed by section. Unique, finished, unreachable | linked from the footer of all 23 node 1 pages that have one |
| `node3/usability/chart.html` | 210 | an empty Dreamweaver template, still carrying the placeholder `EditRegion1` | left as it is |
| `interchapter/Site_2/Blank.html` | 787 | an HTML copy of references. All 38 entries checked against `contents.pdf`; every one is already there | left as it is |
| `node2/pages/00.html` | 670 | identical text to `node2/index.html` | left as it is |
| `node1/.../teaser.html` | 61 | a page holding one video and nothing else | left as it is |
| `node4/.../aut_online.html` | 61 | the same; its video is on the (a)rhetorical page | left as it is |
| `node4/.../autism_is.html` | 61 | the same; its video is on the authoring page | left as it is |
| `node2/.../G5FLPYfu5IQ.html` | 147 | a saved YouTube page from 2011 | left as it is |

Node 1 is the largest node at 26 pages and the easiest to get lost in, which is presumably why
Yergeau built the map. The three node 1 pages that did not get the link are `index.html`, which is
a redirect, `teaser.html`, which has no footer, and `map.html` itself.

Internal links with no target: 15, of which 14 are inside
`node1/.../autistry_2_files/index.html`, a copy of node 4's index saved inside an iWeb `_files`
folder whose relative links all point at node 4's structure. It is not a page of the dissertation.
The one real one is `node4/index.html` requesting `AC_RunActiveContent.js` from a path where it
does not exist; that page embeds no Flash, so nothing is lost by it.

### One inconsistency in the original navigation, left alone

Node 5's lower navigation lists "profession" only on `prof.html` itself; the other six pages omit
it. That is how the deposit is. I added my one item to all seven pages, so the counts now differ
by the same one they differed by before: eight items on `prof.html`, seven elsewhere. Normalising
it would have meant editing Yergeau's navigation beyond the repairs listed above.

## Reading it

**On Windows, double-click `open-site.cmd`.** It serves this folder and opens it in your browser.
Close the black window to stop. It needs Python, finds a free port by itself, and sends nothing
anywhere: the address works only on the machine running it.

Or open `index.html` directly. Every link in the site is relative, so it works with no server at
all; the server is just closer to how the dissertation was meant to be read.

On macOS or Linux, from this folder:

```bash
python3 -m http.server 8103
```

then open http://localhost:8103/ .

This repository is private, so there is no web address for it. Anyone you want to show it to needs
either to clone the repository and run the above, or to watch your screen.

## Provenance of this edition

Built 28 November 2026 from the OhioLINK supplemental zip. The archive it was built from is
unmodified; this is a copy. The build is reproducible: the script walks the archive, drops the
`.flv` files and Mac resource forks, copies the converted MP4s into `video/`, replaces each Flash
block with a `<video>` whose width is taken from the Flash embed it replaces, and rewrites the
three absolute links as relative ones.

The navigation bar was added on 29 November 2026 by `build-navbar.py`, in a second pass over the
folder, and cut back to one line on 30 November 2026. Each of the 112 pages it touched is checked
after every run against the commit before any bar existed, and every one is identical once the
inserted block is removed.

A close reading of the dissertation, written before this edition was built, is kept separately at
`K:\OneDrive\UNM\Dissertation\YERGEAU_2011_DisablingComposition_webtext_read_2026-11-28.md`.

## Keep this repository private

It holds the full text of someone else's dissertation. OhioLINK distributes it for study, and a
private copy made so it can be read and taught from is a different thing from republishing it.
If any of it is to be shown beyond a classroom, Yergeau is the person to ask.
