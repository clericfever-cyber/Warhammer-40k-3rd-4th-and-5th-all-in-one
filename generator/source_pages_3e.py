#!/usr/bin/env python3
"""Printed book pages for 3e-era units, keyed by source catalogue file name.

Pages read from net-clan scans (refs/3e/, refs/SpaceMarines3E.pdf) via OCR
header extraction (work/ocr/<book>.txt) plus visual verification of headers,
contents and page badges. Printed page = PDF page + offset noted per book.
Units whose profiles come from other books (IA, homebrew, other annuals)
are deliberately absent: no page is invented for them.
"""

PAGES = {
    # SpaceMarines3E.pdf: printed page == PDF page (badge 7 on PDF 7).
    "Space Marines (1999).cat": {
        "Leader": 7, "Commander": 7, "Force Commander": 7,
        "Librarian": 7, "Chaplain": 7,
        "Terminator Squad": 8, "Terminator Assault Squad": 9, "Dreadnought": 9,
        "Space Marine Tactical Squad": 10, "Scout Squad": 10,
        "Assault Squad": 12, "Bike Squadron": 12, "Attack Bike Squadron": 12,
        "Scout Bike Squadron": 13, "Land Speeder Squadron": 13,
        "Land Speeder Tornado": 13, "Land Speeder Typhoon": 13,
        "Devastator Squad": 14, "Predator Annihilator": 14, "Predator Destructor": 14,
        "Vindicator": 14, "Whirlwind": 15,
        "Marneus Calgar": 36, "Chief Librarian Tigurius": 38, "Captain Cortez": 38,
        "Emperor's Champion": 39, "Chaplain Xavier": 40,
    },
    # BloodAngels1998.pdf: printed page == PDF page - 1 (badge 5 on PDF 6).
    "Blood Angels (1998).cat": {
        "Blood Angels Leader": 5, "Blood Angels Commander": 5, "Blood Angels Force Commander": 5,
        "Blood Angels Chaplain": 5, "Sanguinary High Priest": 5,
        "Death Company": 6, "Blood Angels Veteran Assault Squad": 7,
        "Blood Angels Scout Squad": 8,
        "Brother Corbulo, Sanguinary High Priest": 19, "Chaplain Lemartes": 19,
        "Chief Librarian Mephiston": 20, "Brother Captain Tycho": 20,
        "Brother Captain Tycho (Death Company)": 20,
    },
    # DarkAngels1999.pdf: printed page == PDF page (badge 7 on PDF 7).
    "Dark Angels (1999).cat": {
        "Dark Angels Leader": 6, "Dark Angels Master": 6, "Dark Angels Librarian": 6,
        "Interrogator-Chaplain": 7, "Deathwing Terminator Squad": 7,
        "Ravenwing Bike Squadron": 8,
        "Ravenwing Land Speed Squadron": 9, "Ravenwing Attack Bike Squadron": 9,
        "Azreal, Keeper of the Truth": 18, "Asmodai, Interrogator-Chaplain": 20,
        "Ezekiel, Keeper of the Book of Salvation": 20,
    },
    # SpaceWolves2000.pdf: printed page == PDF page (diamond badge 27 on PDF 27).
    "Space Wolves (2000).cat": {
        "Wolf Lord": 5, "Wolf Guard Battle Leader": 5,
        "Rune Priest": 6, "Wolf Priest": 6,
        "Venerable Dreadnought": 7,
        "Wolf Scouts": 9, "Iron Priest": 9,
        "Grey Hunter Pack": 10, "Blood Claws Pack": 10,
        "Blood Claws Bike Pack": 11, "Blood Claws Jump Pack": 11,
        "Long Fang Pack": 12, "Leman Russ Exterminator": 12,
        "Wolf Lord Logar Grimnar": 26, "Wolf Lord Ragnar Blackmane": 28,
        "Wolf Priest Ulrik the Slayer": 29,
    },
    # ChaosSpaceMarines1999.pdf: printed page == PDF page (badge 7 on PDF 7).
    # Cultists / cult Terminator variants are not printed in this codex.
    "Chaos Space Marines (1999).cat": {
        "Exalted Champion": 7, "Mighty Champion": 7,
        "Daemon Prince": 8, "Chaos Sorcerer": 8,
        "Bloodthirster": 9, "Great Unclean One": 9, "Lord of Change": 9, "Keeper of Secrets": 9,
        "Chaos Space Marine Veterans": 10,
        "Khorne Berzerkers": 11, "Plague Marines": 11, "Thousand Sons": 12,
        "Chaos Space Marines": 13,
        "Bloodletters": 13, "Plaguebearers": 13, "Daemonettes": 13, "Pink and Blue Horrors": 13,
        "Flesh Hounds": 14, "Fiends of Slaanesh": 14, "Flamers": 14, "Beasts of Nurgle": 14,
        "Chaos Space Marine Bikers": 15, "Juggernauts of Khorne": 15,
        "Steeds of Slaanesh": 15, "Disc of Tzeentch": 15,
        "Chaos Raptors": 16, "Chaos Havocs": 16, "Chaos Obliterators": 17,
        "Noise Marines": 17,
        "Chaos Dreadnought": 18, "Chaos Predator": 18,
        "Abaddon the Despoiler": 22, "Ahriman of the Thousand Sons": 24, "Doomrider": 24,
        "Cypher": 25, "Fallen Angels": 25, "Kharn the Betrayer": 26, "Fabius Bile": 27,
    },
    # ChaosSpaceMarines2002.pdf: printed page == PDF page - 2 (folio 22 on PDF 24).
    # Cult biker/havoc variants are Mark of Chaos options on the base entries.
    "Chaos Space Marines (2002).cat": {
        "Chaos Lord": 22, "Chaos Lieutenant": 22,
        "Greater Daemon": 23, "Chosen": 24,
        "Possessed Chaos Space Marines": 26,
        "Chaos Space Marines": 28,
        "Khorne Berzerkers": 29, "Noise Marines": 29, "Plague Marines": 29, "Rubric Marines": 29,
        "Bloodletters Daemon Pack": 30, "Horror Daemon Pack": 30,
        "Daemonette Daemon Pack": 30, "Plaguebearer Daemon Pack": 30,
        "Nurglings": 31, "Chaos Raptors": 32,
        "Chaos Bikers": 33, "Khorne Berzerker Bikers": 33, "Noise Marine Bikers": 33,
        "Flesh Hounds Daemon Pack": 33, "Screamer Daemon Pack": 33, "Furies Daemon Pack": 33,
        "Chaos Havocs": 34, "Noise Marine Havocs": 34, "Plague Marine Havocs": 34,
        "Chaos Predator": 34, "Chaos Dreadnought": 35, "Chaos Defiler": 37,
        "Fabius Bile": 39,
        "Iron Warrior Exchange Slots": 41, "Night Lord Exchange Slots": 42,
    },
    # Eldar1999.pdf: printed page == PDF page (folios 10/13/15/16 match PDF).
    "Eldar (2000).cat": {
        "Avatar of the Bloody-Handed God": 8, "Farseer": 8,
        "Warp Spiders": 9,
        "Striking Scorpions": 10, "Howling Banshees": 10, "Fire Dragons": 10,
        "Wraithguard": 11, "Rangers": 11,
        "Guardian Storm Squad": 12, "Dire Avengers": 12,
        "Guardian Defender Squad": 13, "Guardian Jetbike Squadron": 13, "Shining Spears": 13,
        "Vyper Squadron": 14, "Swooping Hawks": 14, "Falcon": 14,
        "Fire Prism": 15, "Wraithlord": 15, "War Walker Squadron": 15,
        "Support Weapon Battery": 16, "Dark Reapers": 16,
        "Eldrad Ulthran, Farseer of Ulthwe": 37,
        "Nuadha 'Fireheart', Wild Rider of Saim Hann": 39,
        "Maugan Ra": 40, "Karandras": 40, "Baharroth": 40, "Fuegan": 41, "Asurmen": 41,
    },
    # Orks1999.pdf: printed page == PDF page (folios 13-16 match PDF).
    "Orks (1999).cat": {
        "Warboss": 8,
        "Stormboyz": 10, "Kommandos": 10, "'Ard Boyz": 10,
        "Skarboyz": 11, "Flash Gitz": 11, "Slugga Boyz": 11, "Shoota Boyz": 11,
        "Stikk Bommas": 12, "Burna Boyz": 12, "Tankbustas": 12,
        "Trukk Boyz": 13, "Warbuggies": 13,
        "Warbike Mobz": 14,
        "Lootas": 15, "Killer Kanz": 15, "Ork Deadnought": 15,
        "Battlewagon": 16, "Looted Vehicle": 16,
        "Warlord Ghazghkull Mag Uruk Thraka": 40, "Warlord Nazdreg Ug Urdgrub": 41,
        "Boss Zagstruk and Da Vulcha Boyz": 42, "Mad Dok Grotsnik": 42,
        "Boss Snikrot and Da Redskull Kommandos": 43, "Wazzdakka Gutzmek": 44,
    },
    # DarkEldar1998.pdf: printed page == PDF page (folios 14/22/25/26/30 match).
    # Venom Squad, Kruellagh and Asdrubael Vect are not printed in this scan.
    "Dark Eldar (2001).cat": {
        "Archon Lord": 7, "Dracon Lord": 7, "Haemonculus": 7,
        "Grotesques": 8, "Mandrakes": 8,
        "Wych Dracite": 9, "Warp Beast Pack": 9,
        "Warrior Squad": 10, "Raider Squad": 10,
        "Reaver Jetbike Squad": 11, "Hellions": 11,
        "Dark Eldar Scourges": 12, "Ravager": 12, "Talos": 12,
        "Decapitator": 37,
    },
    # Tau2001.pdf: printed page == PDF page (folio 21/31 at top corner match PDF).
    "Tau (2001).cat": {
        "Shas'el": 22, "Shas'o": 22, "Ethereal": 23,
        "XV8 Crisis Battlesuit Team": 24, "XV15 Stealth Team": 25,
        "Kroot Carnivore Squad": 27,
        "Gun Drone Squadron": 28, "Pathfinder Team": 28,
        "Kroot Hound Pack": 29,
        "XV88 Broadside Battlesuit Team": 30, "Hammerhead Gunship": 31,
        "Commander Farsight": 50, "Aun'shi": 52,
    },
    # Tyranids2001.pdf: printed page == PDF page (folios 10/11/12 match PDF).
    # "Mutable" brood variants share their base entry's datasheet page.
    "Tyranids (2001).cat": {
        "Hive Tyrant": 10, "Mutable Hive Tyrant": 10, "Tyrant Guard Brood": 10,
        "Lictors": 11,
        "Warrior Brood": 12, "Mutable Warrior Brood": 12, "Genestealer Brood": 12,
        "Termagant Brood": 13, "Ripper Swarm": 13, "Hormagaunt Brood": 13,
        "Mutable Gaunt Brood": 13, "Mutable Ripper Swarm Brood": 13,
        "Ravener": 14, "Gargoyle Brood": 14,
        "Carnifex": 15, "Mutable Carnifex": 15, "Zoanthropes": 15,
        "Biovores": 16,
        "Old One Eye": 34,
    },
    # Necrons2002.pdf: printed page == PDF page (folios 19/20/21/23 match PDF).
    "Necrons (2002).cat": {
        "Necron Lord": 18,
        "Pariahs": 19, "Immortals": 19, "Flayed Ones": 19,
        "Warriors": 20,
        "Wraiths": 21, "Destroyers": 21, "Scarab Swarms": 21,
        "Tomb Spyders": 22, "Heavy Destroyers": 22,
        "Monolith": 23,
        "The Nightbringer": 29, "The Deceiver": 31,
    },
    # IndexAstartesIII.pdf = White Dwarf Oct 2001 Iron Hands article; pages are
    # magazine pages (footer 51 on PDF 9). Both entries share that page.
    "Iron Hands (2001).cat": {
        "Iron-Father": 51, "Venerable Dreadnought": 51,
    },
    # Harlequins2000.pdf (BETA insert): printed page == PDF page + 3 (folios 7-10
    # on PDF 4-7).
    "Harlequins (2000).cat": {
        "Great Harlequin": 7, "Shadowseer": 7,
        "Solitaire": 8, "Death Jesters": 8,
        "Harlequin Troupe": 9, "Harlequin Jetbike Troupe": 9,
    },
    # ImperialGuard1999.pdf: printed page == PDF page (folios 12-21 match PDF).
    "Imperial Guard (1999).cat": {
        "Commissar": 13,
        "Hardened Veterans": 14,
        "Storm Troopers": 15, "Ogryns": 15,
        "Ratling Snipers": 16, "Infantry Platoon": 16,
        "Armoured Fist Squad": 17,
        "Hellhound": 18, "Sentinel Squadron": 18,
        "Rough Rider Squad": 19, "Leman Russ Battle Tank": 19,
        "Leman Russ Vanquisher": 20, "Leman Russ Exterminator": 20,
        "Leman Russ Demolisher": 21, "Basilisk": 21, "Griffon": 21,
        "Lord Commander Solar Macharius": 22,
        "Commissar Yarrick": 24, "Nork Deddog": 25,
        "Colonel Schaeffer's Last Chancers": 26,
    },
    # Catachan2001.pdf ("Codex: Catachans" / Deathworld Veteran armies): printed
    # page == PDF page (folio 4 on PDF 4). This is the source book of the
    # Deathworld Veterans catalogue; the Catachan list borrows these entries.
    "Deathworld Veterans (2000).cat": {
        "Deathworld Veteran Command HQ": 3,
        "Catachan Devils Squad": 4, "Deathworld Veteran Assault Team": 4,
        "Deathworld Veteran Snipers": 5, "Deathworld Infantry Platoon": 5,
        "Deathworld Sentinel Squadron": 7, "Deathworld Veterans Patrol": 7,
        "Mortar Heavy Weapons Squad": 8, "Booby Traps": 8,
        "Colonel Iron Hand Straken": 22, "Sly Marbo": 22,
    },
    # CraftworldEldar2000.pdf: printed page == PDF page (folios 10-16 match PDF).
    "Rangers of Alaitoc (2000).cat": {"Alaitoc Path-finders": 19},
    "Saim-Hann Wild Rider Host (2000).cat": {"Wild Rider Chief": 7},
    "Ulthwe The Damned (2000).cat": {
        "Black Guardian Defender Squad": 23, "Black Guardian Storm Squad": 23,
        "Seer Council": 23,
    },
    # Armageddon2000.pdf: printed page == PDF page (folio 11 on PDF 11).
    "Speed Freeks (Armageddon 2000).cat": {
        "Nobz Warbike Mob": 11, "Warbike Outriders": 11,
        "Fighta-Bommerz Raid": 12, "Deth Kopta Squadron": 12,
    },
    "Black Templars (2000).cat": {
        "Black Templar High Marshal": 22, "Black Templar Marshal": 22,
        "Black Templars Squad": 23, "Black Templars Assault Squad": 23,
        "Black Templars Bike Squadron": 23, "Land Raider Crusader": 24,
    },
    "Salamanders (2000).cat": {
        "Salamanders Terminator Squad": 26,
        "Salamanders Tactical Squad": 27, "Salamanders Assault Squad": 27,
        "Salamanders Bike Squadron": 27,
    },
    # DaemonHunters2003.pdf: printed page == PDF page (folio 22 on PDF 22).
    "Daemon Hunters (2003).cat": {
        "Ordo Malleus Inquisitor Lord": 22,
        "Grey Knight Grand Master": 23,
        "Ordo Malleus Inquisitor": 24,
        "Grey Knight Terminators": 25,
        "Officio Assassinorum Operative": 26,
        "Grey Knights": 29,
        "Grey Knight Purgation Squad": 31,
    },
    # WitchHunters2004.pdf: printed page == PDF page - 2 (folio 25 on PDF 27).
    "Witch Hunters (2003).cat": {
        "Ordo Hereticus Inquisitor Lord": 25,
        "Canoness": 26, "Palatine": 26,
        "Ordo Hereticus Inquisitor": 27,
        "Celestian Squad": 29,
        "Officio Assassinorum Operative": 30,
    },
    # ImperialGuard2003.pdf: printed page == PDF page - 2 (folios 38/42 on PDF 40/44).
    # Army list tables are at the back of the book (PDF 39-56).
    "Imperial Guard (2003).cat": {
        "Command Platoon": 38,
        "Sanctioned Psykers": 40, "Commissars": 41, "Priests": 41,
        "Hardened Veterans": 42, "Ogryns": 42,
        "Storm Troopers": 43, "Ratling Squad": 43, "Techpriest Enginseers": 43,
        "Infantry Platoon": 44,
        "Conscript Infantry Platoon": 45, "Armoured Fist Squad": 45,
        "Hellhound": 46, "Rough Rider Squadron": 46,
        "Sentinel Squadron": 47,
        "Heavy Weapons Platoon": 48,
        "Leman Russ Battle Tank": 49, "Leman Russ Demolisher": 49, "Basilisk": 49,
        "Lord Castellan Ursarkar E. Creed": 50,
        "Commissar Yarrick": 52, "Colonel-Commissar Ibram Gaunt": 53,
        "Colonel Schaffer's Last Chancers": 54,
    },
}
