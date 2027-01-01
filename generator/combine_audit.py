import glob
import os
import re
import xml.etree.ElementTree as ET

LAB = re.compile(r"Edition(\)| -)")

C = "{http://www.battlescribe.net/schema/catalogueSchema}"
OUT = "deliverables/combined_editions"


def q(t):
    return C + t


def main():
    gst = ET.parse(os.path.join(OUT, "Warhammer 40,000 Combined Editions.gst")).getroot()
    vis_forces = [e.get("name") for e in gst.iter(q("forceEntry")) if e.get("hidden") != "true"]
    print("gst visible forces (must be none):", vis_forces)
    problems = 0
    for path in sorted(glob.glob(OUT + "/*.cat")):
        r = ET.parse(path).getroot()
        issues = []
        forces = r.find(q("forceEntries"))
        fn = forces[0].get("name") if forces is not None and len(forces) else ""
        if not fn or (fn != "Combined Force (all editions)" and not fn.endswith(" Force") and not fn.endswith("Edition)")):
            issues.append("first force not a valid edition/combined force")
        byid = {e.get("id"): e for e in r.iter() if e.get("id")}
        se = r.find(q("selectionEntries"))
        if se is not None:
            for e in se:
                if e.get("hidden") != "true" and not LAB.search(e.get("name") or ""):
                    issues.append(f"unlabeled root entry {e.get('name')}")
        el = r.find(q("entryLinks"))
        if el is not None:
            for e in el:
                if e.get("hidden") != "true" and not LAB.search(e.get("name") or ""):
                    issues.append(f"unlabeled root link {e.get('name')}")
        root_targets = {e.get("targetId") for e in (el if el is not None else [])}
        root_targets |= {e.get("id") for e in (se if se is not None else [])}
        for e in r.iter(q("entryLink")):
            if e.get("hidden") == "true":
                continue
            t = byid.get(e.get("targetId"))
            if t is None or t.tag != q("selectionEntry"):
                continue
            ty = t.get("type")
            is_char = any("Character" in (c.get("name") or "") for c in t.iter(q("categoryLink"))) or \
                any((i.get("name") or "") == "Independent Character" for i in t.iter(q("infoLink"))) or \
                any((i.get("name") or "") and ((i.get("name") in (t.get("name") or "")) or ((t.get("name") or "") in i.get("name"))) for i in t.iter(q("infoLink")))
            if ty == "unit" or (ty == "model" and (t.get("id") in root_targets or is_char)):
                if not LAB.search(e.get("name") or ""):
                    issues.append(f"unlabeled unit link {e.get('name')}")
        if issues:
            problems += 1
            print(os.path.basename(path), "->", len(issues), "issues")
            for i in issues[:6]:
                print("   ", i)
    print("AUDIT CLEAN" if problems == 0 and not vis_forces else f"AUDIT: {problems} files with issues")


if __name__ == "__main__":
    main()
