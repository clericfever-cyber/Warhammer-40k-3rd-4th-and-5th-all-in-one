# Warhammer 40,000 — Combined Editions (3rd / 4th / 5th)

One army list per faction, combining every edition's version of that faction.
Each top-level unit and character is labeled with its edition in parentheses,
and with its source when an edition contributes several lists to the same
faction — e.g. **Saint Celestine (5th Edition)** next to **Saint Celestine
(3rd Edition - Witch Hunters)**, or **Ursarkar Creed (3rd Edition - Cadian)** /
**(3rd Edition - 2003 / Eye of Terror)** alongside the 5th-edition Creed.

Force-organisation slots exist **per edition**, including the Independent
Character slot: `Independent Character (3rd Edition)`, `Character (4th Edition)`,
`Independent Character (5th Edition)`, plus `HQ (3rd Edition)`, `Troops (5th
Edition)`, etc. (The 5E source data models Independent Character as a rule
rather than a slot, so the combined system synthesizes the 5E IC slot and
assigns every 5E character carrying that rule to it.) A **Combined Force (all
editions)** entry lets a single roster mix editions; per-edition mission forces
from the original game systems are kept as well (labeled with their edition).

Naming: every top-level unit/character gets `(<edition>)`; the source is added
— `(<edition> - <source>)` — only when the same name would otherwise appear
twice from the same edition (e.g. Battle Sisters Squad from Witch Hunters and
from CA2001). Nested unit choices (e.g. a Priest inside Allied Contingents,
retinues, dedicated transports) are labeled the same way, so every recruitable
unit shows its edition. Each edition keeps its own stats: Saint Celestine
(3rd Edition) has WS 5, Saint Celestine (5th Edition) has WS 7.

Forces: the first/default force is **Combined Force (all editions)**, and every
other force in a merged catalogue also accepts all editions' slots, so any army
can recruit cross-edition. The original single-edition mission forces from the
game systems are kept only as hidden anchors (they would otherwise lock a
roster into one edition's force org). Apocalypse / Super-Heavy are fieldable
slots, so Forge World titans and flyers can be taken.

Imperial Armour: the Forge World / Imperial Armour armies are kept as separate
per-formation lists (Armoured Company, Armoured Battle Group, IG Armoured
Company, Krieg, Elysian, Deathworld, Cityfighting, PDF, Steel Legion, Tanith,
Salvar, Armageddon, etc.), because each formation's mandatory composition is not
compatible with the others in a single combined force. The 5E Imperium
titans/flyers form their own list with a fieldable Apocalypse slot. Cadian and
Catachan also appear as labeled copies in the Imperial Guard list. Within a
formation list, required selections (e.g. an Armoured Company's Command Tank)
are auto-added by the builder as the datasheet mandates.

## Files

| File | Role |
|------|------|
| `Warhammer 40,000 Combined Editions.gst` | Combined game system: union of the 3E/4E/5E profile types, per-edition force slots, single Points cost type |
| `<faction> (Combined).cat` | One merged catalogue per faction (62 families) |
| `generator/combine_generate.py` | The merger script (rebuilds everything from the source repos) |
| `generator/combine_validate.py` | ID/link/condition validator for the merged output |

## Sources

- 3rd Edition: `ksnyder1986/Warhammer-40k-3rd-Edition` data (Codex 1999/2000/2001/2002/2003 lists, Witch Hunters, Daemon Hunters, Eye of Terror, Chapter Approved, Imperial Armour…).
- 4th Edition: `TrappedInAmber/…4th-Edition…` data (Kothra-based), including the 3E-codex-content files hosted there (labeled 3rd Edition).
- 5th Edition: `AnonymousCheese/WH40K5E` (the full 23-catalogue 5E set used by NewRecruit, incl. Sisters of Battle and Witch Hunters); the user-provided `5e compressed` pack and `Matt-Tansley/wh40k-5th-edition` are fallbacks.
- Reference PDFs: the user's 3E/4E/3E-addition/5E MediaFire packs (all four are scanned-codex collections, used for verification).

## How it works

- Every source catalogue is copied into its faction's merged catalogue with
  edition-prefixed IDs (no ID collisions), keeping all nested options, rules
  and profiles intact.
- Points are unified to a single **Points** cost type so a mixed-edition roster
  totals correctly; each entry keeps its edition's printed points.
- Categories: force slots are duplicated per edition with the edition suffix;
  unit-type tags (Infantry, Vehicle, Psyker, …) are shared across editions.
- Cross-catalogue references (e.g. White Scars → Daemon Hunters armoury) are
  resolved by pulling the referenced catalogue in as a hidden library.
- Duplicates are intentional: the same character can appear once per edition /
  source, exactly as requested.

## Installing in NewRecruit

Add the folder as a custom data source / GitHub repository; the game system is
**"Warhammer 40,000 Combined Editions"**. Pick a faction catalogue, then either
the *Combined Force (all editions)* to mix, or a single-edition force.

## Notes & limitations

- Rules text is each edition's own; mixing editions in one roster is a
  homebrew/house-rule choice — agree with your opponent.
- Edition-specific special rules (e.g. 3E vs 5E morale) are not reconciled;
  the list presents both editions' entries side by side as requested.
- Conditions that tested "is this force catalogue X" (allied-contingent
  gating) are remapped to the merged catalogue, so in a combined force they
  evaluate against the combined list itself.
- 5E coverage depends on the 5E pack; rerun the generator after it lands to
  refresh every family with the full 5E set.
