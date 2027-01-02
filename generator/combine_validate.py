import glob
import os
import sys
import xml.etree.ElementTree as ET
from collections import Counter

OUT = sys.argv[1] if len(sys.argv) > 1 else "deliverables/combined_editions"
GST_NAME = sys.argv[2] if len(sys.argv) > 2 else "Warhammer 40,000 Combined Editions.gst"


def ids_targets(path):
    r = ET.parse(path).getroot()
    ids, targets, childs = [], [], []
    for e in r.iter():
        if e.get("id"):
            ids.append(e.get("id"))
        if e.get("targetId"):
            targets.append((e.tag.split("}")[-1], e.get("name"), e.get("targetId")))
        c = e.get("childId")
        if c and c not in ("any", "model", "unit", "self"):
            childs.append(c)
    return ids, targets, childs


def main():
    gst = os.path.join(OUT, GST_NAME)
    guniv = {e.get("id") for e in ET.parse(gst).getroot().iter() if e.get("id")}
    ok = True
    for path in sorted(glob.glob(OUT + "/*.cat")):
        ids, targets, childs = ids_targets(path)
        dup = {i for i, n in Counter(ids).items() if n > 1}
        univ = set(ids) | guniv
        unres = [(t, n, x) for t, n, x in targets if x not in univ]
        unch = [c for c in childs if c not in univ]
        status = "OK"
        if dup or unres or unch:
            ok = False
            status = f"DUP={len(dup)} UNRES={len(unres)} UNCHILD={len(unch)}"
        print(f"{os.path.basename(path):45} ids={len(ids):5} -> {status}")
        for t, n, x in unres[:8]:
            print("   UNRES", t, n, x)
        for c in unch[:8]:
            print("   UNCHILD", c)
        for d in list(dup)[:8]:
            print("   DUP", d)
    print("ALL OK" if ok else "PROBLEMS FOUND")


if __name__ == "__main__":
    main()
