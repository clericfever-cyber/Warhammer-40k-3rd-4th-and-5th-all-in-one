# Warhammer 40,000 — Combined Editions (3rd / 4th / 5th)

**One army list per faction per edition.** Each list uses *that edition's*
formation / force-organisation rules (so auto-fills and build formations are
correct for the edition), but its **unit pool is drawn from every edition** of
that faction, with each entry labeled by its source edition in parentheses.

Example — Sisters of Battle:
- **Sisters of Battle (3rd Edition)** uses 3E formation rules and includes, in
  its HQ slot, both its own 3E Celestine and **Saint Celestine (5th Edition)**.
- **Sisters of Battle (5th Edition)** uses 5E formation rules and includes
  **Saint Celestine (3rd Edition)** and **Redemptionists (3rd Edition)**
  alongside its own 5E roster.

This keeps incompatible formation rules separate (one edition per list) while
still letting any edition's army recruit the same units from other editions.

Naming: every top-level unit/character gets `(<edition>)`; the source is added —
`(<edition> - <source>)` — only when the same name would otherwise appear twice
from the same edition (e.g. Battle Sisters Squad from Witch Hunters vs CA2001).
Nested unit choices (retinues, transports, a Priest inside Allied Contingents)
are labeled the same way. Each edition keeps its own stats: Saint Celestine
(3rd Edition) WS 5 vs (5th Edition) WS 7.

Forces: each list's default force is the **host edition's force** (e.g.
"3rd Edition Force"), carrying that edition's slots and constraints.
Cross-edition units are categorized into the host edition's matching slots
(HQ→HQ, Troops→Troops, IC→IC), so they count toward the host formation.
Apocalypse / Super-Heavy are fieldable slots for Forge World titans/flyers.
Original mission forces are kept only as hidden anchors.

Imperial Armour: kept as separate per-formation lists (Armoured Company,
Armoured Battle Group, IG Armoured Company, Krieg, Elysian, Deathworld,
Cityfighting, PDF, Steel Legion, Tanith, Salvar, Armageddon, …), because each
formation's mandatory composition is not compatible with the others. The 5E
Imperium titans/flyers form their own list. Within a formation list, required
selections (e.g. an Armoured Company's Command Tank) auto-add as the datasheet
mandates. Imperial Guard is split into separate army lists — 3rd Edition
(1999), Eye of Terror (2003), Cadian, Catachan, and 5th Edition — because each
has its own mandatory command/formation selections that would otherwise
auto-add into a combined list.

Apocalypse Reload: split into one list per race for ease of use — Imperial
Guard, Space Marines, Orks, Eldar, Tyranids, Tau, Necrons and Chaos (the Chaos
list pools the Chaos Space Marine and Chaos Daemon formations). Each list
offers only its race's formations and super-heavy datasheets; every entry
carries its composition, special rules and points in its description.
The Reload transcription was re-verified against the book's printed contents
page and every datasheet header: 54 Reload entries (the 51 contents-listed
formations plus the 'Armoured Fist' Mechanised Platoon, Deffkopta Big Choppa
Skwadron and Skyhammer Orbital Strike Element variants that share a page with
another formation), with verbatim special rules and corrected points.
Every unit and character profile ends with a Source line at the bottom:
Apocalypse / White Dwarf entries cite the printed page (e.g. "Source:
Apocalypse Reload (4th Edition), p. 9."), and 3rd-edition units cite their
source book plus its printed page where the book is held as a scan (e.g.
"Source: Space Marines (1999), p. 10."). Pages were read from net-clan scans
of the 3e codexes and supplements (contents, datasheet headers and page
folios) — never invented. Books currently page-mapped: Space Marines 1999,
Blood Angels 1998, Dark Angels 1999, Space Wolves 2000, Chaos Space Marines
1999 & 2002, Eldar 2000, Dark Eldar 2001, Orks 1999, Tau 2001, Imperial Guard
1999 & 2003, Tyranids 2001, Necrons 2002, Daemon Hunters 2003, Witch Hunters
2003, plus Deathworld Veterans/Catachans, Craftworld Eldar, Harlequins BETA,
Index Astartes III (Iron Hands) and Armageddon 2000 (Black Templars,
Salamanders, Speed Freeks). Units whose profiles come from books not held as
scans (4e/5e codexes, Imperial Armour, Chapter Approved / Eye of Terror /
White Dwarf / Citadel Journal articles, homebrew additions) cite the book
title only. Entries borrowed across catalogues (e.g. Catachan's Imperial
Guard vehicles) cite the book that owns the profile.
White Dwarf 351 (March 2009) datasheets are included in the same lists,
source-labeled `(4th Edition - White Dwarf 351)`: Shadowsword and Stormlord
(Imperial Guard), Kustom Stompa, Stompa Mob and Goff Rok'n'Rolla (Orks).
White Dwarf 352 (April 2009, Liber Apocalyptica: "Titan Killer!") adds two
Imperial Guard entries, source-labeled `(4th Edition - White Dwarf 352)`:
the Shadowsword Domination Force formation (200 + models) and The Iron Saint
(850 pts), the unique Shadowsword of Major Pious Korren.

Datasheets held in the game system's shared pool are source-labeled there:
Cypher and Fallen Angels are the White Dwarf 281 (UK, May 2003) "Heroes &
Villains of the 41st Millennium" datasheets (p. 107, verified against the
magazine scan); the Deathwatch Kill Team cites Chapter Approved 2001; the
generic 5e Space Marine vehicles (Rhino, Razorback, Predator, Land Raiders,
Dreadnoughts, Land Speeders, bikes, Repulsor, Gladiator…) cite their owning
5e codex. A companion package, **White Dwarf Collected** (separate zip),
gathers every White Dwarf-origin army list — the Index Astartes chapter
articles (WD248/249/257/259/262/281/283), the WD-insert codexes (Assassins
WD235, Catachans WD243), the WD281 Fallen, and the WD351/352 Apocalypse
datasheets — split by faction/formation and edition.

## Files

| File | Role |
|------|------|
| `Warhammer 40,000 Combined Editions.gst` | Combined game system: union of 3E/4E/5E profile types, per-edition force slots, single Points cost type |
| `<faction>-<edition>.cat` | One list per faction per edition / army (94 lists), cross-edition unit pool |
| `apocalypse-reload-<race>-4e.cat` | Apocalypse formations split by race (8 lists, 61 entries): 54 from Apocalypse Reload + 5 from White Dwarf 351 + 2 from White Dwarf 352 |
| `generator/combine_generate.py` | The generator (rebuilds everything from the source repos) |
| `generator/apoc_data.py` | Apocalypse entry assembly: verified Reload transcription + White Dwarf 351/352 datasheets, with printed pages |
| `generator/apoc_reload_data.py` | Verbatim Apocalypse Reload transcription (54 formations, printed page per entry) |
| `generator/combine_validate.py` | ID/link/condition validator |
| `generator/combine_audit.py` | Label/force/character audit |
| `generator/source_pages_3e.py` | Printed-page map per 3e source book (read from scans) |
| `generator/source_audit.py` | Checks every top-level unit carries a Source line / page |

## Sources

- 3rd Edition: `ksnyder1986/Warhammer-40k-3rd-Edition` (Codex 1999–2003, Witch Hunters, Daemon Hunters, Eye of Terror, Chapter Approved, Imperial Armour…).
- 4th Edition: `TrappedInAmber/…4th-Edition…` (Kothra-based), incl. 3E-codex-content files hosted there (labeled 3rd Edition).
- 5th Edition: `AnonymousCheese/WH40K5E` (the full 23-catalogue 5E set used by NewRecruit); user `5e compressed` pack and `Matt-Tansley/wh40k-5th-edition` as fallbacks.
- Reference PDFs: the user's 3E/4E/3E-addition/5E MediaFire packs (scanned codices, used for verification).
- 3e page reference scans: net-clan.com `/PDFS/Warhammer40K3E/` (3e codexes plus Armageddon 2000, Craftworld Eldar, Harlequins BETA, Index Astartes, Catachans/Deathworld Veterans), used to read printed pages for the Source lines.
- White Dwarf UK scans (issues 248, 249, 257, 259, 262, 281, 283): files.spawningpool.net White Dwarf archive; issue/article/page cross-checks via Lexicanum's Index Astartes article list and White Dwarf issue pages, and Bell of Lost Souls retrospectives.

## How it works

- For each faction and each host edition, all editions' source catalogues are
  copied in with edition-prefixed IDs (no collisions), keeping nested options,
  rules and profiles intact.
- Every edition's force-org categories are normalized onto the **host**
  edition's slots, so cross-edition units fill the host formation correctly.
- Points unified to a single **Points** cost type; each entry keeps its
  edition's printed points.
- Cross-catalogue references resolved by pulling the referenced catalogue in as
  a hidden library. Duplicates (same character per edition/source) are intentional.

## Installing in NewRecruit

Add the folder as a custom data source / GitHub repository; the game system is
**"Warhammer 40,000 Combined Editions"**. Pick the faction **and edition** list
you want to build (e.g. "Sisters Of Battle (3rd Edition)"); its force uses that
edition's rules while offering cross-edition units.

## Notes & limitations

- Mixing editions' units in one roster is a homebrew/house-rule choice — agree
  with your opponent. Edition special rules (morale, etc.) are not reconciled.
- A unit keeps its own edition's composition/auto-fill; only the *formation*
  rules come from the host edition.
- Conditions that tested "is this force catalogue X" are remapped to the list's
  own catalogue id.
- White Dwarf 351's Doomhammer / Banehammer / Banesword / Stormsword variants
  are illustrated on pp26-27 but their datasheets were web-only ("visit our
  website to download datasheets for these tanks") and are not in the magazine;
  they are not included until those sheets are sourced. White Dwarf 352's
  "Visit our Website" box repeats the same web-only offer; its printed 40k
  Apocalypse content is the two Imperial Guard entries listed above.
