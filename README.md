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
mandates. Imperial Guard is split by edition (3rd / 5th), with Cadian/Catachan
as source-labeled copies inside the 3rd-edition list.

## Files

| File | Role |
|------|------|
| `Warhammer 40,000 Combined Editions.gst` | Combined game system: union of 3E/4E/5E profile types, per-edition force slots, single Points cost type |
| `<faction>-<edition>.cat` | One list per faction per edition (91 lists), cross-edition unit pool |
| `generator/combine_generate.py` | The generator (rebuilds everything from the source repos) |
| `generator/combine_validate.py` | ID/link/condition validator |
| `generator/combine_audit.py` | Label/force/character audit |

## Sources

- 3rd Edition: `ksnyder1986/Warhammer-40k-3rd-Edition` (Codex 1999–2003, Witch Hunters, Daemon Hunters, Eye of Terror, Chapter Approved, Imperial Armour…).
- 4th Edition: `TrappedInAmber/…4th-Edition…` (Kothra-based), incl. 3E-codex-content files hosted there (labeled 3rd Edition).
- 5th Edition: `AnonymousCheese/WH40K5E` (the full 23-catalogue 5E set used by NewRecruit); user `5e compressed` pack and `Matt-Tansley/wh40k-5th-edition` as fallbacks.
- Reference PDFs: the user's 3E/4E/3E-addition/5E MediaFire packs (scanned codices, used for verification).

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
