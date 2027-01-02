#!/usr/bin/env python3
"""Check every top-level unit/character in the combined catalogues carries a
Source line, and report how many carry a printed page."""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

C = "{http://www.battlescribe.net/schema/catalogueSchema}"
DIR = sys.argv[1] if len(sys.argv) > 1 else "deliverables/combined_editions"
total = with_src = with_page = 0
gaps = []
G = "{http://www.battlescribe.net/schema/gameSystemSchema}"
gst_shared = {}
for g in sorted(glob.glob(DIR + "/*.gst")):
    gr = ET.parse(g).getroot()
    for cont in ("sharedSelectionEntries", "sharedSelectionEntryGroups"):
        e = gr.find(G + cont)
        if e is not None:
            for d in e.iter():
                if d.get("id") and d.tag in (G + "selectionEntry",):
                    gst_shared[d.get("id")] = d
for f in sorted(glob.glob(DIR + "/*.cat")):
    root = ET.parse(f).getroot()
    shared = dict(gst_shared)
    for cont in ("sharedSelectionEntries", "sharedSelectionEntryGroups"):
        e = root.find(C + cont)
        if e is not None:
            for d in e:
                if d.get("id"):
                    shared[d.get("id")] = d
    tops = []
    se = root.find(C + "selectionEntries")
    if se is not None:
        tops += [d for d in se if d.get("type") in ("unit", "model")]
    elc = root.find(C + "entryLinks")
    if elc is not None:
        for e in elc:
            t = shared.get(e.get("targetId"))
            if t is not None and t.get("type") in ("unit", "model"):
                tops.append(t)
    n_src = n_page = 0
    for d in tops:
        desc = d.find(C + "description")
        if desc is None:
            desc = d.find(G + "description")
        txt = desc.text if desc is not None and desc.text else ""
        if not txt:
            r = d.find(C + "rules/" + C + "rule/" + C + "description")
            if r is None:
                r = d.find(G + "rules/" + G + "rule/" + G + "description")
            txt = r.text if r is not None and r.text else ""
        m = re.search(r"^Source: (.+)$", txt, re.M)
        if m:
            n_src += 1
            if ", p. " in m.group(1):
                n_page += 1
        else:
            gaps.append((os.path.basename(f), d.get("name")))
    total += len(tops)
    with_src += n_src
    with_page += n_page
    print(f"{os.path.basename(f)}: tops={len(tops)} source={n_src} page={n_page}")
print(f"TOTAL tops={total} source={with_src} page={with_page}")
if gaps:
    print("GAPS:")
    for g in gaps:
        print("  ", g[0], "|", g[1])
else:
    print("NO GAPS")
