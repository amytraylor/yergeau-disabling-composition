# The contents of each node, in Yergeau's order, with Yergeau's labels.
#
# Every label here is anchor text he wrote, harvested from the deposit's own
# navigation; nothing is invented and nothing is shortened. Non-ASCII characters
# in his labels are written as HTML entities so the inserted block stays ASCII.
#
# Each node is a list of groups; a group is (caption or None, [(label, href), ...]).
# A caption is used only where his own labels are bare numbers (node 1).
# The grouping is the grouping his own menus make, and carries no meaning of mine.
#
# From 30 November 2026 none of this is printed into the page. The navigation
# bar lists the nodes and nothing else, because a per-node contents row made it
# three lines tall and every page already carries his own menu for its node.
# build-navbar.py still reads this file to check the folder: it refuses to run
# if a page listed here is missing, listed twice or filed under another node, or
# if a page turns up in a node that is neither listed here nor a known orphan.
# It is also the record of his order and of the three places his own materials
# disagree about it.
#
# Order sources, page by page:
#   node 1        map.html, "Navigating this node". His iWeb navbar on each page
#                 puts Axiology before Design; the site map puts Design first.
#                 Both are his. The site map is used here.
#   node 2        the next-page chain through the node, which matches the three
#                 headings on its index page.
#   node 3        the NAVIGATION row, then each section's own menu.
#   node 4        the node 4 bar, then each section's own menu.
#   node 5        the menu on six of its seven pages. That menu omits
#                 "profession"; prof.html's own menu has it, after classroom,
#                 which is where it is placed here.
#   interchapter  the next-page chain, then the three reference pages it links
#                 inline. His four section images caption spectrumizing.html as
#                 "spectrumizing"; his navbar captions the same page "composing".
#                 The image caption is used here.
#
# Pages left off: the eight that nothing in the deposit links to, listed in the
# README. Putting them in a contents list would claim a place for them that the
# deposit does not give them.

N1 = "node1/entry_into_the_domain_of_symbols/"
N2 = "node2/"
N3 = "node3/"
N4 = "node4/"
N5 = "node5/"
IC = "interchapter/Site_2/"

NODE_PAGES = {
    "n1": [
        ("Introduction", [(str(i), N1 + n) for i, n in enumerate(
            ["introduction.html", "introduction_2.html", "introduction_3.html",
             "introduction_4.html", "introduction_5.html", "introduction_6.html"], 1)]),
        ("Design", [(str(i), N1 + n) for i, n in enumerate(
            ["design.html", "design_2.html", "design_3.html", "design_4.html",
             "design_5.html"], 1)]),
        ("Axiology", [(str(i), N1 + n) for i, n in enumerate(
            ["axiology.html", "axiology_2.html", "axiology_3.html", "axiology_4.html",
             "axiology_5.html", "axiology_6.html"], 1)]),
        ("Synaesthesia", [(str(i), N1 + n) for i, n in enumerate(
            ["synaesthesia.html", "synaesthesia_2.html"], 1)]),
        ("Audience", [(str(i), N1 + n) for i, n in enumerate(
            ["audience.html", "audience_2.html"], 1)]),
        ("Autistry", [(str(i), N1 + n) for i, n in enumerate(
            ["autistry.html", "autistry_2.html"], 1)]),
        (None, [("site map", N1 + "map.html")]),
    ],
    "n2": [
        (None, [("opening", N2 + "index.html"),
                ("intro", N2 + "pages/intro.html"),
                ("positionality: mine", N2 + "pages/positionality.html"),
                ("the number 7", N2 + "pages/seven.html")]),
        (None, [("synaesthesia", N2 + "pages/syn.html"),
                ("super crips &#8212; they&#8217;re what&#8217;s for dinner", N2 + "pages/super.html"),
                ("naturalizing the pathological", N2 + "pages/natural.html"),
                ("synaesthetic semiotics", N2 + "pages/semiotics.html")]),
        (None, [("shiny", N2 + "pages/shiny.html"),
                ("shiny, happy pwds", N2 + "pages/pwds.html"),
                ("shininess as distraction", N2 + "pages/distract.html"),
                ("shininess as distortion", N2 + "pages/distort.html"),
                ("shininess as displacement", N2 + "pages/displace.html"),
                ("shiny, happy multimodal compositionists", N2 + "pages/mcomp.html")]),
        (None, [("node 2&#8217;s cover page", N2 + "pages/cover.html")]),
    ],
    "n3": [
        (None, [("abstract", N3 + "index.html")]),
        (None, [("CDA", N3 + "cda/index.html"),
                ("positionality", N3 + "cda/position.html"),
                ("power in/over discourse", N3 + "cda/power.html"),
                ("multimodality", N3 + "cda/multi.html"),
                ("textual corpus", N3 + "cda/corpus.html")]),
        (None, [("USABILITY", N3 + "usability/index.html"),
                ("cognition", N3 + "usability/cognition.html"),
                ("norming", N3 + "usability/norming.html"),
                ("discussion", N3 + "usability/discuss.html"),
                ("a rehabilitative profession", N3 + "usability/rehab.html"),
                ("retrofitting 101", N3 + "usability/retro.html")]),
        (None, [("accessibility", N3 + "accessibility/index.html"),
                ("foregrounding &amp; backgrounding", N3 + "accessibility/grounding.html"),
                ("naturalization", N3 + "accessibility/natural.html"),
                ("shiny audiences", N3 + "accessibility/shiny.html"),
                ("universal design", N3 + "accessibility/ud.html")]),
    ],
    "n4": [
        (None, [("node 4", N4 + "index.html"),
                ("entry", N4 + "pages/entry.html")]),
        (None, [("neurodiversity", N4 + "pages/nd/index.html"),
                ("Disability studies", N4 + "pages/nd/ds.html"),
                ("Neurorhetorics", N4 + "pages/nd/neurorhet.html"),
                ("DALN", N4 + "pages/nd/daln.html"),
                ("Autie-ethnography", N4 + "pages/nd/autie.html")]),
        (None, [("authoring", N4 + "pages/authoring/index.html"),
                ("diagnosis", N4 + "pages/authoring/diagnosis.html"),
                ("theory of mind", N4 + "pages/authoring/tom.html"),
                ("ethos", N4 + "pages/authoring/ethos.html")]),
        (None, [("(a)rhetorical", N4 + "pages/arhetorical/index.html"),
                ("perseveration", N4 + "pages/arhetorical/perseveration.html"),
                ("disruption", N4 + "pages/arhetorical/disruption.html"),
                ("silence", N4 + "pages/arhetorical/silence.html")]),
        (None, [("questions", N4 + "pages/questions.html")]),
    ],
    "n5": [
        (None, [("beginnings", N5 + "index.html"),
                ("shininess", N5 + "pages/shiny.html"),
                ("universal design", N5 + "pages/design.html"),
                ("classroom", N5 + "pages/classroom.html"),
                ("profession", N5 + "pages/prof.html"),
                ("scholarly activism", N5 + "pages/schol.html"),
                ("rehab", N5 + "pages/rehab.html"),
                ("unplaced videos", N5 + "pages/unplaced.html")]),
    ],
    "ic": [
        (None, [("// autism 2.0", IC + "___autism_2.0.html")]),
        (None, [("spectrumizing", IC + "spectrumizing.html"),
                ("positionality", IC + "positionality.html"),
                ("metaphor", IC + "metaphor.html")]),
        (None, [("composing", IC + "composing.html"),
                ("spectrum functions", IC + "spectrum.html"),
                ("pathology", IC + "pathology.html")]),
        (None, [("analyzing", IC + "analyzing.html")]),
        (None, [("power in/over rhetoric", IC + "rhetoric.html"),
                ("part 2", IC + "rhetoric2.html"),
                ("part 3", IC + "rhetoric3.html")]),
        (None, [("power in/over audience", IC + "audience.html"),
                ("part 2", IC + "audience2.html"),
                ("part 3", IC + "audience3.html"),
                ("part 4", IC + "audience4.html"),
                ("part 5", IC + "audience5.html")]),
        (None, [("power in/over genre", IC + "genre.html"),
                ("part 2", IC + "genre2.html")]),
        (None, [("power in/over metaphor", IC + "metaphor1.html")]),
        (None, [("acting", IC + "acting.html"),
                ("part 2", IC + "acting2.html")]),
        (None, [("full essay", IC + "articles.html"),
                ("endnotes", IC + "endnotes.html"),
                ("See Table 1", IC + "figures.html")]),
    ],
}

# The eight pages nothing in the deposit links to. They keep their bar and stay
# reachable; they are simply not placed in a contents list.
ORPHANS = {
    "node1/entry_into_the_domain_of_symbols/teaser.html",
    "node2/pages/00.html",
    "node3/usability/chart.html",
    "node4/pages/arhetorical/aut_online.html",
    "node4/pages/authoring/autism_is.html",
    "interchapter/Site_2/Blank.html",
}
