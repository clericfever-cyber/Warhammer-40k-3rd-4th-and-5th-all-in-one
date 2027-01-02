#!/usr/bin/env python3
"""Combine 3rd/4th/5th edition WH40k data into per-faction merged army lists.

Every top-level unit/character entry is labeled with its edition (and source
when an edition contributes several lists to the same faction). Force-org
slots (incl. Independent Character) exist per edition, e.g.
"Independent Character (5th Edition)". A "Combined Force (all editions)"
force lets a roster mix editions.
"""
import copy
import glob
import os
import re
import xml.etree.ElementTree as ET

import source_pages_3e

C = "http://www.battlescribe.net/schema/catalogueSchema"
G = "http://www.battlescribe.net/schema/gameSystemSchema"
ET.register_namespace("", C)


def q(t):
    return f"{{{C}}}{t}"


def L(t):
    return t.split("}")[-1]


OUT = "deliverables/combined_editions"
COMB_GST_ID = "sys-c0mb-345e-0001"
PTS = "4deb-313d-6685-f48b"

FOC = {"HQ", "Elites", "Troops", "Fast Attack", "Heavy Support", "Dedicated Transport",
       "Independent Character", "Character", "Configuration", "Force Customization",
       "No Force Org", "No Force Org Slot", "Additional Units",
       "Apocalypse", "Super-Heavy"}

# (key, label, repo dir, gst path) - 5e resolved at runtime
EDS = {
    "3e": ("3rd Edition", "ks-3e", "ks-3e/Warhammer 40k 3rd Edition.gst"),
    "4e": ("4th Edition", "tia-4e", "tia-4e/Warhammer 40,000 4th Edition.gst"),
}


def resolve_5e():
    z = sorted(glob.glob("refs/editions/5e/**/*.gst", recursive=True))
    if z:
        cats = sorted(glob.glob("refs/editions/5e/**/*.cat", recursive=True))
        return ("5th Edition", "refs/editions/5e", z[0], cats)
    if os.path.exists("wh5e-full/Warhammer 40,000 5e.gst"):
        cats = sorted(glob.glob("wh5e-full/*.cat"))
        return ("5th Edition", "wh5e-full", "wh5e-full/Warhammer 40,000 5e.gst", cats)
    cats = sorted(glob.glob("wh5e/cat/**/*.cat", recursive=True))
    return ("5th Edition", "wh5e", "wh5e/wh40k-5th-edition.gst", cats)


def cat_files(ed):
    if ed == "5e":
        return resolve_5e()[3]
    return sorted(glob.glob(EDS[ed][1] + "/*.cat"))


_PARSE_CACHE = {}


def parse(f):
    if f not in _PARSE_CACHE:
        _PARSE_CACHE[f] = ET.parse(f).getroot()
    return _PARSE_CACHE[f]


_CAT_INDEX = None


def cat_index():
    global _CAT_INDEX
    if _CAT_INDEX is None:
        _CAT_INDEX = {}
        for ed in list(EDS) + ["5e"]:
            for f in cat_files(ed):
                _CAT_INDEX[parse(f).get("id")] = (ed, f)
    return _CAT_INDEX


_ID_INDEX = None


def id_index():
    global _ID_INDEX
    if _ID_INDEX is None:
        _ID_INDEX = {}
        for ed in list(EDS) + ["5e"]:
            for f in cat_files(ed):
                for i in all_ids(parse(f)):
                    _ID_INDEX.setdefault(i, (ed, f))
    return _ID_INDEX


GST_SRC = {
    "8fef-9ae0-66c3-1628": "Source: White Dwarf 281, p. 107.",
    "0f82-b6c4-2a66-d15f": "Source: White Dwarf 281, p. 107.",
    "1004-74e9-5ee6-c51f": "Source: Chapter Approved 2001.",
    "0d60-dbbe-9e17-5648": "Source: Space Marines.",
    "0761-9e60-dce9-7b3d": "Source: Space Marines.",
    "392a-15f6-d475-8511": "Source: Space Marines.",
    "5abf-2c54-24ab-27ec": "Source: Space Marines.",
    "4960-81b0-2a4d-29ff": "Source: Space Marines.",
    "99ba-d906-b347-e4e3": "Source: Space Marines.",
    "8cc0-a205-f73d-4ff9": "Source: Space Marines.",
    "4e7d-fd20-d351-dac9": "Source: Space Marines.",
    "57d0-d692-2492-52c0": "Source: Space Marines.",
    "4a6e-2df9-cfdb-f638": "Source: Space Marines.",
    "b6e6-1b4f-3612-da46": "Source: Space Marines.",
    "b998-d706-044f-7ce1": "Source: Space Marines.",
    "b556-6668-cc88-ab99": "Source: Space Marines.",
    "b8fb-3d05-1547-38bc": "Source: Space Marines.",
    "5def-579e-0664-ce34": "Source: Blood Angels.",
    "6d09-26ec-be7b-fadd": "Source: Blood Angels.",
}

GST_KEPT = set()


def all_ids(root):
    return {e.get("id") for e in root.iter() if e.get("id")}


# ---- combined game system ---------------------------------------------------
def build_gst():
    gst = ET.Element(f"{{{G}}}gameSystem", {"id": COMB_GST_ID, "name": "Warhammer 40,000 Combined Editions",
                                           "revision": "1", "battleScribeVersion": "2.03",
                                           "author": "homebrew combined-editions generator"})
    cost_types = ET.SubElement(gst, f"{{{G}}}costTypes")
    ET.SubElement(cost_types, f"{{{G}}}costType", {"id": PTS, "name": "Points", "defaultCostLimit": "-1"})
    cat_entries = ET.SubElement(gst, f"{{{G}}}categoryEntries")
    ptypes = ET.SubElement(gst, f"{{{G}}}profileTypes")
    shared_rules = ET.SubElement(gst, f"{{{G}}}sharedRules")
    shared_profiles = ET.SubElement(gst, f"{{{G}}}sharedProfiles")
    shared_entries = ET.SubElement(gst, f"{{{G}}}sharedSelectionEntries")
    shared_groups = ET.SubElement(gst, f"{{{G}}}sharedSelectionEntryGroups")
    shared_ig = ET.SubElement(gst, f"{{{G}}}sharedInfoGroups")
    catmap, costmap, gstremap, forcemap, catname, foc_by_name = {}, {}, {}, {}, {}, {}
    tag_ids = {}
    seen_ids = set()
    forces_dst = ET.SubElement(gst, f"{{{G}}}forceEntries")

    def keep_or_prefix(e, ed):
        i = e.get("id")
        if i in seen_ids:
            new = f"{ed}-{i}"
            gstremap[i] = new
            e.set("id", new)
        seen_ids.add(e.get("id"))
        return e

    eds = list(EDS.items()) + [("5e", resolve_5e()[:3])]
    for ed, (label, repo, gstpath) in eds:
        r = parse(gstpath)
        costmap[ed] = {}
        catmap[ed] = {}
        catname[ed] = {}
        foc_by_name[ed] = {}
        for e in r.iter():
            t = L(e.tag)
            if t == "costType":
                costmap[ed][e.get("id")] = PTS
            elif t == "categoryEntry":
                name = e.get("name")
                if name in FOC:
                    new = f"comb-{ed}-{e.get('id')}"
                    ce = copy.deepcopy(e)
                    ce.set("id", new)
                    ce.set("name", f"{name} ({label})")
                    for d in ce.iter():
                        if d.get("id") and d is not ce:
                            d.set("id", f"{new}-{d.get('id')}")
                    cat_entries.append(ce)
                    catmap[ed][e.get("id")] = new
                    canon = "IC" if name in ("Independent Character", "Character") else name
                    catname[ed][e.get("id")] = canon
                    foc_by_name[ed][canon] = new
                else:
                    if name not in tag_ids:
                        ce = copy.deepcopy(e)
                        tag_ids[name] = ce.get("id")
                        seen_ids.add(ce.get("id"))
                        cat_entries.append(ce)
                    catmap[ed][e.get("id")] = tag_ids[name]
            elif t == "profileType":
                if e.get("id") not in seen_ids:
                    ptypes.append(copy.deepcopy(e))
                    seen_ids.add(e.get("id"))
        for cont, dst in (("sharedRules", shared_rules), ("sharedProfiles", shared_profiles),
                          ("sharedSelectionEntries", shared_entries), ("sharedSelectionEntryGroups", shared_groups),
                          ("sharedInfoGroups", shared_ig)):
            src = r.find(f"{{{G}}}{cont}")
            if src is None:
                continue
            for e in src:
                dst.append(keep_or_prefix(copy.deepcopy(e), ed))
        forcemap[ed] = {}
        fe = r.find(f"{{{G}}}forceEntries")
        if fe is not None:
            for e in fe:
                ce = copy.deepcopy(e)
                old = ce.get("id")
                new = f"comb-{ed}-{old}"
                forcemap[ed][old] = new
                ce.set("id", new)
                ce.set("name", (ce.get("name") or "Force") + f" ({label})")
                # single-edition mission forces would trap rosters in one
                # edition's FOC; keep them only as hidden id anchors
                ce.set("hidden", "true")
                for d in ce.iter():
                    if d is not ce and d.get("id"):
                        d.set("id", f"{new}-{d.get('id')}")
                    for a in ("targetId", "childId"):
                        v = d.get(a)
                        if v in catmap[ed]:
                            d.set(a, catmap[ed][v])
                forces_dst.append(ce)
    # 5E data models Independent Character as a rule, not a slot; synthesize one
    ET.SubElement(cat_entries, f"{{{G}}}categoryEntry",
                  {"id": "comb-5e-ic", "name": "Independent Character (5th Edition)", "hidden": "false"})
    foc_by_name.setdefault("5e", {})["IC"] = "comb-5e-ic"
    ET.SubElement(cat_entries, f"{{{G}}}categoryEntry",
                  {"id": "comb-4e-apoc", "name": "Apocalypse (4th Edition)", "hidden": "false"})
    GST_KEPT.update(all_ids(gst))
    return gst, catmap, costmap, gstremap, forcemap, catname, foc_by_name


# ---- faction merge ----------------------------------------------------------
def find_source(ed, needle):
    files = cat_files(ed)
    for f in files:
        if os.path.basename(f)[:-4].lower() == needle.lower():
            return f
    for f in files:
        if needle.lower() in os.path.basename(f).lower():
            return f
    return None


def schema_ed_for(path, ed):
    # tia-4e "(3E)" files are 3rd-edition content in the 4E schema
    return ed


def label_for(path, ed):
    base = os.path.basename(path)
    if "(3E)" in base or "(3rd Ed)" in base:
        return "3rd Edition"
    return EDS[ed][0] if ed in EDS else resolve_5e()[0]


def merge_faction(fam, sources, gstmaps, outdir, host=None):
    catmap, costmap, gstremap, forcemap, catname, foc_by_name = gstmaps
    hostlabel = (EDS[host][0] if host in EDS else resolve_5e()[0]) if host else None
    root_id = f"comb-{fam}-{host}" if host else f"comb-{fam}"
    root_name = (fam.replace("-", " ").title() + f" ({hostlabel})") if host else fam.replace("-", " ").title() + " (Combined Editions)"
    parsed = []
    for ed, path, short in sources:
        parsed.append({"ed": ed, "path": path, "short": short, "root": parse(path),
                       "label": label_for(path, ed), "tag": f"{ed}{len(parsed)}",
                       "book": parse(path).get("name")})
    # pull catalogue-linked libraries as shared-only sources
    pool = list(parsed)
    for _ in range(8):
        added = False
        for s in list(pool):
            own = all_ids(s["root"])
            refs = set()
            for d in s["root"].iter():
                for a in ("targetId", "childId"):
                    v = d.get(a)
                    if v and v not in own and v not in ("any", "model", "unit"):
                        refs.add(v)
            for v in refs:
                if (v in catmap.get(s["ed"], {}) or v in costmap.get(s["ed"], {})
                        or v in forcemap.get(s["ed"], {}) or v in GST_KEPT):
                    continue
                hit = id_index().get(v) or cat_index().get(v)
                if hit and hit[1] not in [x["path"] for x in pool]:
                    ed2, f = hit
                    pool.append({"ed": ed2, "path": f, "short": "lib", "root": parse(f),
                                 "label": label_for(f, ed2), "tag": f"{ed2}L{len(pool)}", "lib": True})
                    added = True
        if not added:
            break
    parsed = pool
    root_ids = {s["root"].get("id") for s in parsed}
    idmaps = {}
    for s in parsed:
        idmaps[s["path"]] = {i: s["tag"] + "-" + i for i in all_ids(s["root"])}
    faction_map = {}
    for m in idmaps.values():
        faction_map.update(m)
    ed_counts = {}
    for s in parsed:
        if not s.get("lib"):
            ed_counts[s["label"]] = ed_counts.get(s["label"], 0) + 1
    name_counts = {}
    for s in parsed:
        if s.get("lib"):
            continue
        r = s["root"]
        names = []
        se = r.find(q("selectionEntries"))
        if se is not None:
            names += [e.get("name") for e in se]
        elc = r.find(q("entryLinks"))
        if elc is not None:
            names += [e.get("name") for e in elc]
        gr = r.find(q("selectionEntryGroups"))
        if gr is not None:
            for d in gr.iter():
                if (d.tag == q("selectionEntry") and d.get("type") in ("unit", "model")) or d.tag == q("entryLink"):
                    names.append(d.get("name"))
        for n in names:
            name_counts[(s["label"], n)] = name_counts.get((s["label"], n), 0) + 1
    g5 = parse(resolve_5e()[2])
    ric5e = next((e.get("id") for e in g5.iter()
                  if e.get("name") == "Independent Character" and L(e.tag) in ("rule", "profile")), None)
    ic_ids = {}
    for s in parsed:
        if s["ed"] != "5e":
            continue
        ric = next((e.get("id") for e in s["root"].iter(q("rule"))
                    if e.get("name") == "Independent Character"), None) or ric5e
        if ric:
            ic_ids[s["path"]] = {e.get("id") for e in s["root"].iter(q("selectionEntry"))
                                 if any(i.get("targetId") == ric for i in e.iter(q("infoLink")))}

    def remap_val(v, s):
        # force-instance checks against a source catalogue become checks
        # against the merged catalogue itself
        if v in root_ids:
            return root_id
        if v in idmaps[s["path"]]:
            return idmaps[s["path"]][v]
        if v in faction_map:
            return faction_map[v]
        if v in catmap.get(s["ed"], {}):
            return catmap[s["ed"]][v]
        if v in forcemap.get(s["ed"], {}):
            return forcemap[s["ed"]][v]
        if v in costmap.get(s["ed"], {}):
            return costmap[s["ed"]][v]
        if v in gstremap:
            return gstremap[v]
        return v

    def remap_tree(e, s, own_ids=True):
        for d in e.iter():
            if own_ids and d.get("id"):
                d.set("id", remap_val(d.get("id"), s))
            for a in ("targetId", "childId", "defaultSelectionEntryId", "field"):
                v = d.get(a)
                if v:
                    d.set(a, remap_val(v, s))
            v = d.get("typeId")
            if v:
                d.set("typeId", remap_val(v, s))
        return e

    def suffix(s, name):
        if name_counts.get((s["label"], name), 1) > 1:
            return f" ({s['label']} - {s['short']})"
        return f" ({s['label']})"

    def add_ic(d, s):
        ids = ic_ids.get(s["path"])
        if not ids:
            return
        key = d.get("id") if d.tag == q("selectionEntry") else d.get("targetId")
        if key in ids:
            cl = d.find(q("categoryLinks"))
            if cl is None:
                cl = ET.SubElement(d, q("categoryLinks"))
            ET.SubElement(cl, q("categoryLink"),
                          {"id": f"ic5e-{s['tag']}-{key}", "name": "Independent Character",
                           "targetId": "comb-5e-ic", "hidden": "false", "primary": "false"})

    root = ET.Element(q("catalogue"), {"id": root_id, "name": root_name,
                                       "revision": "1", "battleScribeVersion": "2.03",
                                       "gameSystemId": COMB_GST_ID, "author": "homebrew combined-editions generator"})
    containers = {}
    for cont in ("sharedSelectionEntries", "sharedSelectionEntryGroups", "sharedRules", "sharedProfiles", "sharedInfoGroups"):
        containers[cont] = ET.SubElement(root, q(cont))
    root_se = ET.SubElement(root, q("selectionEntries"))
    root_el = ET.SubElement(root, q("entryLinks"))
    root_gr = ET.SubElement(root, q("selectionEntryGroups"))
    root_cat = ET.SubElement(root, q("categoryEntries"))
    root_rules = ET.SubElement(root, q("rules"))
    root_profiles = ET.SubElement(root, q("profiles"))
    root_ig = ET.SubElement(root, q("infoGroups"))
    forces = ET.SubElement(root, q("forceEntries"))

    def add_all_slots(fe):
        cl = fe.find(q("categoryLinks"))
        if cl is None:
            cl = ET.SubElement(fe, q("categoryLinks"))
        have = {c.get("targetId") for c in cl}
        for ed, m in catmap.items():
            for orig, new in m.items():
                if new.startswith("comb-") and new not in have:
                    ET.SubElement(cl, q("categoryLink"), {"id": f"{fe.get('id')}-{new}", "name": "slot",
                                                          "targetId": new, "hidden": "false", "primary": "false"})
                    have.add(new)
        if "comb-5e-ic" not in have:
            ET.SubElement(cl, q("categoryLink"), {"id": f"{fe.get('id')}-ic5e", "name": "slot",
                                                  "targetId": "comb-5e-ic", "hidden": "false", "primary": "false"})

    if host:
        # host-edition force: this edition's formation rules; unit pool is cross-edition
        hf = ET.SubElement(forces, q("forceEntry"), {"id": f"comb-force-{fam}-{host}", "name": f"{hostlabel} Force"})
        hcl = ET.SubElement(hf, q("categoryLinks"))
        for name, cid in foc_by_name[host].items():
            ET.SubElement(hcl, q("categoryLink"), {"id": f"hf-{fam}-{host}-{cid}", "name": "slot",
                                                   "targetId": cid, "hidden": "false", "primary": "false"})
    else:
        cf = ET.SubElement(forces, q("forceEntry"), {"id": f"comb-force-{fam}", "name": "Combined Force (all editions)"})
        add_all_slots(cf)
    for s in parsed:
        r = s["root"]
        for cont in containers:
            src = r.find(q(cont))
            if src is not None:
                for e in src:
                    containers[cont].append(remap_tree(copy.deepcopy(e), s))
        for cont, dst in (("rules", root_rules), ("profiles", root_profiles), ("infoGroups", root_ig)):
            src = r.find(q(cont))
            if src is not None:
                for e in src:
                    dst.append(remap_tree(copy.deepcopy(e), s))
        if s.get("lib"):
            src = r.find(q("selectionEntries"))
            if src is not None:
                for e in src:
                    containers["sharedSelectionEntries"].append(remap_tree(copy.deepcopy(e), s))
            src = r.find(q("forceEntries"))
            if src is not None:
                for e in src:
                    e = remap_tree(copy.deepcopy(e), s)
                    e.set("hidden", "true")
                    forces.append(e)
            src = r.find(q("entryLinks"))
            if src is not None:
                for e in src:
                    e = remap_tree(copy.deepcopy(e), s)
                    e.set("hidden", "true")
                    root_el.append(e)
        for cont, dst in (("categoryEntries", root_cat), ("selectionEntryGroups", root_gr)):
            src = r.find(q(cont))
            if src is not None:
                for e in src:
                    e = copy.deepcopy(e)
                    if cont == "selectionEntryGroups" and not s.get("lib"):
                        for d in e.iter():
                            if (d.tag == q("selectionEntry") and d.get("type") in ("unit", "model")) or d.tag == q("entryLink"):
                                add_ic(d, s)
                                b = d.get("name") or ""
                                d.set("name", b + suffix(s, b))
                    dst.append(remap_tree(e, s))
        if s.get("lib"):
            continue
        src = r.find(q("selectionEntries"))
        if src is not None:
            for e in src:
                e = copy.deepcopy(e)
                add_ic(e, s)
                b = e.get("name") or ""
                e = remap_tree(e, s)
                e.set("name", b + suffix(s, b))
                root_se.append(e)
        src = r.find(q("entryLinks"))
        if src is not None:
            for e in src:
                e = copy.deepcopy(e)
                add_ic(e, s)
                b = e.get("name") or ""
                e = remap_tree(e, s)
                e.set("name", b + suffix(s, b))
                root_el.append(e)
        src = r.find(q("forceEntries"))
        if src is not None:
            for e in src:
                e = remap_tree(copy.deepcopy(e), s)
                b = e.get("name") or "Force"
                e.set("name", b + suffix(s, b))
                if host:
                    e.set("hidden", "true")
                else:
                    add_all_slots(e)
                forces.append(e)
    # label nested unit choices (e.g. Priest inside Allied Contingents) too
    ent_by_id = {e.get("id"): e for e in root.iter(q("selectionEntry"))}
    tag_src = {s["tag"]: s for s in parsed}

    def src_of(i):
        for t, s in tag_src.items():
            if (i or "").startswith(t + "-"):
                return s
        return None

    def lab(s):
        if s.get("lib") or s["short"] == "lib":
            return f" ({s['label']})"
        return f" ({s['label']} - {s['short']})" if ed_counts.get(s["label"], 1) > 1 else f" ({s['label']})"

    rootids = {}
    for s in parsed:
        ids = set()
        se = s["root"].find(q("selectionEntries"))
        if se is not None:
            ids |= {e.get("id") for e in se if e.get("type") in ("unit", "model")}
        elc = s["root"].find(q("entryLinks"))
        if elc is not None:
            ids |= {e.get("targetId") for e in elc}
        rootids[s["path"]] = {idmaps[s["path"]].get(i, i) for i in ids}
    lab_re = re.compile(r"Edition(\)| -)")
    for d in list(root.iter()):
        n = d.get("name") or ""
        if lab_re.search(n):
            continue
        s = src_of(d.get("id"))
        if s is None:
            continue
        def is_char(t):
            if any("Character" in (c.get("name") or "") for c in t.iter(q("categoryLink"))):
                return True
            if any((i.get("name") or "") == "Independent Character" for i in t.iter(q("infoLink"))):
                return True
            tn = t.get("name") or ""
            return any((i.get("name") or "") and ((i.get("name") in tn) or (tn in i.get("name"))) for i in t.iter(q("infoLink")))
        if d.tag == q("entryLink"):
            t = ent_by_id.get(d.get("targetId"))
            if t is None:
                continue
            ty = t.get("type")
            ts = src_of(t.get("id")) or s
            if ty == "unit" or (ty == "model" and (t.get("id") in rootids.get(ts["path"], set()) or is_char(t))):
                d.set("name", n + lab(s))
        elif d.tag == q("selectionEntry"):
            ty = d.get("type")
            if ty == "unit" or (ty == "model" and (d.get("id") in rootids.get(s["path"], set()) or is_char(d))):
                d.set("name", n + lab(s))
    # top-level entryLinks that borrow their entry from a library catalogue
    lib_linked = {}
    for s in parsed:
        elc = s["root"].find(q("entryLinks"))
        if elc is None:
            continue
        own = all_ids(s["root"])
        for e in elc:
            t = e.get("targetId")
            if t in own:
                continue
            for ls in parsed:
                if ls.get("lib") and t in all_ids(ls["root"]):
                    lib_linked[ls["tag"] + "-" + t] = ls
    # source attribution at the bottom of each top-level unit/character profile
    for d in root.iter(q("selectionEntry")):
        i = d.get("id") or ""
        if d.get("type") not in ("unit", "model"):
            continue
        s = src_of(i)
        if s is None:
            continue
        if i in lib_linked:
            owner = lib_linked[i]
            book = owner.get("book") or parse(owner["path"]).get("name") or owner["short"]
            key = os.path.basename(owner["path"])
        elif i in rootids.get(s["path"], set()):
            book = s.get("book") or parse(s["path"]).get("name") or s["short"]
            key = os.path.basename(s["path"])
        else:
            continue
        base = re.sub(r" \((?:3rd|4th|5th) Edition(?: - [^)]*)?\)$", "", d.get("name") or "")
        page = source_pages_3e.PAGES.get(key, {}).get(base)
        line = f"Source: {book}, p. {page}." if page else f"Source: {book}."
        desc = d.find(q("description"))
        if desc is None:
            desc = ET.Element(q("description"))
            d.insert(0, desc)
        desc.text = (desc.text.rstrip() + "\n\n" + line) if desc.text else line
    if host:
        # normalize every edition's FOC categories onto the host edition's slots
        focid_name = {}
        for ed, m in catmap.items():
            for orig, cid in m.items():
                if cid.startswith("comb-"):
                    focid_name[cid] = catname[ed][orig]
        focid_name["comb-5e-ic"] = "IC"
        for d in root.iter():
            for a in ("targetId", "childId"):
                v = d.get(a)
                if v in focid_name:
                    hid = foc_by_name[host].get(focid_name[v])
                    if hid:
                        d.set(a, hid)
        # foreign-edition units must be optional choices, not force auto-includes
        for e in list(root_se) + list(root_el):
            s = src_of(e.get("id"))
            if s is None or s["ed"] == host:
                continue
            for c in e.iter(q("constraint")):
                if c.get("type") == "min" and c.get("scope") in ("force", "roster"):
                    c.set("value", "0")
    seen = set()
    for d in root.iter():
        i = d.get("id")
        if i:
            if i in seen:
                n = 2
                while f"{i}-{n}" in seen:
                    n += 1
                d.set("id", f"{i}-{n}")
            seen.add(d.get("id"))
    os.makedirs(outdir, exist_ok=True)
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    out = os.path.join(outdir, (f"{fam}-{host}" if host else fam + " (Combined)") + ".cat")
    tree.write(out, encoding="UTF-8", xml_declaration=True)
    return out


MAPPING = [
    ("sisters-of-battle", [("3e", "Witch Hunters (2003)", "Witch Hunters"),
                           ("3e", "Sisters of Battle (Chapter Approved 2001)", "CA2001"),
                           ("5e", "Sisters of Battle", "Sisters")]),
    ("imperial-guard-3rd-edition", [("3e", "Imperial Guard (1999)", "1999")]),
    ("imperial-guard-eye-of-terror", [("3e", "Imperial Guard (2003)", "2003 / Eye of Terror")]),
    ("cadian-shock-troops", [("3e", "Cadian Shock Troops (2003)", "Cadian")]),
    ("catachan", [("3e", "Catachan (2000)", "Catachan")]),
    ("imperial-guard-5th-edition", [("5e", "Imperial Guard", "5e")]),
    ("space-marines", [("3e", "Space Marines (1999)", "1999"),
                       ("4e", "Space Marines (4E)", "4e"),
                       ("5e", "Space Marines", "5e")]),
    ("black-templars", [("3e", "Black Templars (2000)", "2000"),
                        ("4e", "Black Templars (4E)", "4e"),
                        ("5e", "Black Templars", "5e")]),
    ("blood-angels", [("3e", "Blood Angels (1998)", "1998"),
                      ("4e", "Blood Angels (3E)", "3E codex"),
                      ("4e", "Blood Angels (4E)", "4e"),
                      ("5e", "Blood Angels", "5e")]),
    ("dark-angels", [("3e", "Dark Angels (1999)", "1999"),
                     ("4e", "Dark Angels (3E)", "3E codex"),
                     ("4e", "Dark Angels (4E)", "4e"),
                     ("5e", "Dark Angels", "5e")]),
    ("space-wolves", [("3e", "Space Wolves (2000)", "2000"),
                      ("4e", "Space Wolves (3E)", "3E codex"),
                      ("5e", "Space Wolves", "5e")]),
    ("chaos-space-marines", [("3e", "Chaos Space Marines (1999)", "1999"),
                             ("3e", "Chaos Space Marines (2002)", "2002"),
                             ("4e", "Chaos Space Marines (4E)", "4e"),
                             ("5e", "Chaos Space Marines", "5e")]),
    ("eldar", [("3e", "Eldar (2000)", "2000"),
               ("4e", "Eldar (4E)", "4e"),
               ("5e", "Eldar", "5e")]),
    ("dark-eldar", [("3e", "Dark Eldar (2001)", "2001"),
                    ("5e", "Dark Eldar", "5e")]),
    ("orks", [("3e", "Orks (1999)", "1999"),
              ("4e", "Orks (4E)", "4e"),
              ("5e", "Orks", "5e")]),
    ("tau", [("3e", "Tau (2001)", "2001"),
             ("4e", "Tau Empire (4E)", "4e"),
             ("5e", "Tau Empire", "5e")]),
    ("tyranids", [("3e", "Tyranids (2001)", "2001"),
                  ("4e", "Tyranids (4E)", "4e"),
                  ("5e", "Tyranids (3rd Ed)", "3rd Ed codex"),
                  ("5e", "Tyranids", "5e")]),
    ("necrons", [("3e", "Necrons (2002)", "2002"),
                 ("5e", "Necrons", "5e")]),
    ("chaos-daemons", [("4e", "Chaos Daemons (4E)", "4e"),
                       ("5e", "Chaos Daemons", "5e")]),
    ("daemon-hunters", [("3e", "Daemon Hunters (2003)", "2003")]),
    ("grey-knights", [("5e", "Grey Knights", "5e")]),
]


APOC_RACES = [("imperial-guard", "Imperial Guard"), ("space-marines", "Space Marines"), ("orks", "Orks"),
              ("eldar", "Eldar"), ("tyranids", "Tyranids"), ("tau", "Tau"), ("necrons", "Necrons"),
              ("chaos", "Chaos")]


def build_apocalypse(outdir):
    import apoc_data
    os.makedirs(outdir, exist_ok=True)
    outs = []
    for race, label in APOC_RACES:
        title = f"Apocalypse Reload {label} (4th Edition)"
        root = ET.Element(q("catalogue"), {"id": f"comb-apocalypse-reload-{race}-4e", "name": title,
                                           "revision": "1", "battleScribeVersion": "2.03",
                                           "gameSystemId": COMB_GST_ID, "author": "homebrew combined-editions generator"})
        forces = ET.SubElement(root, q("forceEntries"))
        fe = ET.SubElement(forces, q("forceEntry"), {"id": f"comb-force-apoc-{race}", "name": title})
        cl = ET.SubElement(fe, q("categoryLinks"))
        ET.SubElement(cl, q("categoryLink"), {"id": f"apoc-slot-{race}", "name": "Apocalypse", "targetId": "comb-4e-apoc",
                                              "hidden": "false", "primary": "true"})
        se = ET.SubElement(root, q("selectionEntries"))
        for i, a in enumerate(apoc_data.APOC):
            if a.get("race") != race:
                continue
            eid = f"apoc-{race}-{i:02d}"
            e = ET.SubElement(se, q("selectionEntry"), {"id": eid, "name": a["name"] + f" (4th Edition - {a.get('source', 'Apocalypse Reload')})",
                                                        "type": "unit", "hidden": "false", "import": "true", "collective": "false"})
            cl2 = ET.SubElement(e, q("categoryLinks"))
            ET.SubElement(cl2, q("categoryLink"), {"id": eid + "-cat", "name": "Apocalypse", "targetId": "comb-4e-apoc",
                                                   "hidden": "false", "primary": "true"})
            costs = ET.SubElement(e, q("costs"))
            ET.SubElement(costs, q("cost"), {"name": "Points", "typeId": PTS, "value": str(a["pts"])})
            desc = "FORMATION:\n" + "\n".join(" - " + c for c in a["comp"])
            if a.get("stats"):
                desc += "\n\nDATASHEET: " + a["stats"]
            desc += "\n\nSPECIAL RULES:\n" + "\n".join(f"{n}: {t}" for n, t in a["rules"])
            if a["plus"]:
                desc += f"\n\nPoints: {a['pts']} + {a.get('plus_label', 'models')}."
            if a.get("points_note"):
                desc += f"\n\nPoints: {a['points_note']}"
            desc += f"\n\nSource: {a.get('source', 'Apocalypse Reload')} (4th Edition), p. {a['page']}."
            rules = ET.SubElement(e, q("rules"))
            r = ET.SubElement(rules, q("rule"), {"id": eid + "-rule", "name": a["name"], "hidden": "false"})
            ET.SubElement(r, q("description")).text = desc
        tree = ET.ElementTree(root)
        ET.indent(tree, space="  ")
        out = os.path.join(outdir, f"apocalypse-reload-{race}-4e.cat")
        tree.write(out, encoding="UTF-8", xml_declaration=True)
        outs.append(out)
    return outs


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def main():
    gst, catmap, costmap, gstremap, forcemap, catname, foc_by_name = build_gst()
    # Cypher / Fallen Angels are WD281 datasheets held in the gst shared pool;
    # the 5e gst pools generic SM vehicles reused by every chapter catalogue
    for d in gst.iter(f"{{{G}}}selectionEntry"):
        line = GST_SRC.get(d.get("id"))
        if not line:
            continue
        desc = d.find(f"{{{G}}}description")
        if desc is None:
            desc = ET.Element(f"{{{G}}}description")
            d.insert(0, desc)
        desc.text = (desc.text.rstrip() + "\n\n" + line) if desc.text else line
    os.makedirs(OUT, exist_ok=True)
    gt = ET.ElementTree(gst)
    ET.indent(gt, space="  ")
    # NewRecruit's parser matches the raw root tag name: the gst must use the
    # default gameSystem namespace (no ns0: prefix), catalogues the catalogue one
    ET.register_namespace("", G)
    gt.write(os.path.join(OUT, "Warhammer 40,000 Combined Editions.gst"), encoding="UTF-8", xml_declaration=True)
    ET.register_namespace("", C)
    used = set()
    families = list(MAPPING)
    for fam, specs in families:
        for ed, needle, short in specs:
            f = find_source(ed, needle)
            if f:
                used.add(f)
    # every remaining catalogue becomes its own edition-labeled family
    for ed in list(EDS) + ["5e"]:
        for f in cat_files(ed):
            if f not in used:
                base = os.path.basename(f)[:-4]
                families.append((slug(base), [(ed, base, base)]))
                used.add(f)
    for fam, specs in families:
        sources = []
        for ed, needle, short in specs:
            f = find_source(ed, needle)
            if f:
                sources.append((ed, f, short))
        if not sources:
            continue
        for host in dict.fromkeys(ed for ed, _, _ in sources):
            out = merge_faction(fam, sources, (catmap, costmap, gstremap, forcemap, catname, foc_by_name), OUT, host=host)
            print("wrote", os.path.basename(out))
    for out in build_apocalypse(OUT):
        print("wrote", os.path.basename(out))


if __name__ == "__main__":
    main()
