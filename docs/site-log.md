# Site log

The one source of Academy's Backlog and Changelog pages (S-PAGES, 15 Nov 2026): `kit/build.py` renders both from the two tables below and from nothing else. `docs/BACKLOG.md`, `docs/CHANGELOG.md` and `kit/CHANGELOG.md` stay the full records in the repo; they are not on the site.

Rules for an entry (`docs/method.md` §8):
- **Next**: one row per item still to do, in the overall order (#, from 1, no gaps); **Done**: one row per item done, any order (the pages sort newest first), the date as `YYYY-MM-DD` (the first day, where the work ran over several).
- **Code**: the item's short name: a unit's code (PB1, IA3), a history course's syllabus unit (G12 for Greece unit 12, R0–3 for Rome units 0 to 3), the backlog row's code for anything else (P96, S-PAGES), and K plus the session number for a site change of the kit's early sessions (K1 to K11), which had no row code. Keep it short: the column is narrow on a phone.
- **Area**: one of Mythology (Greece, Rome, Egypt, Persia, Norse, Celts), Marketing (courses A and PB), AI (courses B and BW), UX, Sports (courses SP and AC; named Coaching until 19 Nov 2026), Supply Chain (courses SCE, SCP, AIE and WA), Academy (the site and its method).
- **Sentence**: one plain sentence for an ordinary reader: what it is (Next) or what happened (Done). No model names, token counts, script or file names, row mechanics (rows, chats, prompts, corrections, mirrors), agent or audit vocabulary, and no private term (`kit/private-terms.txt`; `python3 kit/private_terms.py` scans this file). No `|` in a sentence.
- **One entry per item**: a unit, a course milestone or a visible site change. Housekeeping, corrections and re-checks are folded into the item they served, never listed on their own. A proposed item enters Next only when it is confirmed; a withdrawn one leaves it.
- The chat that closes a backlog row moves its entry from Next to Done (or adds it to Done), renumbers Next, and adds an entry to Next for each item it confirms into the queue.

## Next

| # | Code | Area | What it is |
|---|---|---|---|
| 1 | SCP1 | Supply Chain | Write SCP1, The planning map, the words and the evidence, for Supply Chain Planning for Product Teams. |
| 2 | SCP2 | Supply Chain | Write SCP2, Demand and its data, for Supply Chain Planning for Product Teams. |
| 3 | SCP3 | Supply Chain | Write SCP3, Forecasting methods, for Supply Chain Planning for Product Teams. |
| 4 | SCP4 | Supply Chain | Write SCP4, Forecast error and what it is used for, for Supply Chain Planning for Product Teams. |
| 5 | SCP5 | Supply Chain | Write SCP5, Judgment, overrides and the demand planner, for Supply Chain Planning for Product Teams. |
| 6 | SCP6 | Supply Chain | Write SCP6, Why inventory exists and how much, for Supply Chain Planning for Product Teams. |
| 7 | SCP7 | Supply Chain | Write SCP7, Replenishment, for Supply Chain Planning for Product Teams. |
| 8 | SCP8 | Supply Chain | Write SCP8, The network: stock in more than one place, for Supply Chain Planning for Product Teams. |
| 9 | SCP9 | Supply Chain | Write SCP9, Supply planning for makers, for Supply Chain Planning for Product Teams. |
| 10 | SCP10 | Supply Chain | Write SCP10, Retail and distribution planning, for Supply Chain Planning for Product Teams. |
| 11 | SCP11 | Supply Chain | Write SCP11, Sales and operations planning, for Supply Chain Planning for Product Teams. |
| 12 | SCP12 | Supply Chain | Write SCP12, Where the plan meets execution, for Supply Chain Planning for Product Teams. |
| 13 | SCP13 | Supply Chain | Write SCP13, The planning system as a product, for Supply Chain Planning for Product Teams. |
| 14 | SCP14 | Supply Chain | Write SCP14, Planners as users, for Supply Chain Planning for Product Teams. |
| 15 | SCP15 | Supply Chain | Write SCP15, Buying planning software: what differs, for Supply Chain Planning for Product Teams. |
| 16 | SCP16 | Supply Chain | Write SCP16, Capstone: one planning product memo, for Supply Chain Planning for Product Teams. |
| 17 | DD-SCP1 | Supply Chain | Write DD-SCP1, Deep dive: planning as companies have published it, for Supply Chain Planning for Product Teams. |
| 18 | DD-SCP2 | Supply Chain | Write DD-SCP2, Deep dive: the hard numbers, for Supply Chain Planning for Product Teams. |
| 19 | AIE1 | Supply Chain | Write AIE1, What counts as AI here, for AI in Supply Chain Execution. |
| 20 | AIE2 | Supply Chain | Write AIE2, Optimisation and rules: the AI that was already there, for AI in Supply Chain Execution. |
| 21 | AIE3 | Supply Chain | Write AIE3, Prediction: what machine learning adds, for AI in Supply Chain Execution. |
| 22 | AIE4 | Supply Chain | Write AIE4, Generative models and agents, for AI in Supply Chain Execution. |
| 23 | AIE5 | Supply Chain | Write AIE5, The field evidence, read in full, for AI in Supply Chain Execution. |
| 24 | AIE6 | Supply Chain | Write AIE6, In the warehouse, for AI in Supply Chain Execution. |
| 25 | AIE7 | Supply Chain | Write AIE7, In transport, for AI in Supply Chain Execution. |
| 26 | AIE8 | Supply Chain | Write AIE8, In order management, for AI in Supply Chain Execution. |
| 27 | AIE9 | Supply Chain | Write AIE9, The person in the loop, for AI in Supply Chain Execution. |
| 28 | AIE10 | Supply Chain | Write AIE10, Risk, rules and accountability, for AI in Supply Chain Execution. |
| 29 | AIE11 | Supply Chain | Write AIE11, Reading an AI claim, for AI in Supply Chain Execution. |
| 30 | AIE12 | Supply Chain | Write AIE12, Money and the pilot, for AI in Supply Chain Execution. |
| 31 | AIE13 | Supply Chain | Write AIE13, Capstone: one feature, argued, for AI in Supply Chain Execution. |
| 32 | DD-AIE1 | Supply Chain | Write DD-AIE1, Deep dive: algorithmic management on the floor, for AI in Supply Chain Execution. |
| 33 | AC1 | Sports | Write AC1, The job, the map and the evidence, for Managing an Athlete's Career. |
| 34 | AC2 | Sports | Write AC2, Three hats: coach, sponsor, representative, for Managing an Athlete's Career. |
| 35 | AC3 | Sports | Write AC3, The rules that bind what an athlete may sell, for Managing an Athlete's Career. |
| 36 | AC4 | Sports | Write AC4, The minor first, for Managing an Athlete's Career. |
| 37 | AC5 | Sports | Write AC5, Funding and the season's money, for Managing an Athlete's Career. |
| 38 | AC6 | Sports | Write AC6, What the athlete has to sell, for Managing an Athlete's Career. |
| 39 | AC7 | Sports | Write AC7, Building marketability without building a persona, for Managing an Athlete's Career. |
| 40 | AC8 | Sports | Write AC8, What a sponsor buys, for Managing an Athlete's Career. |
| 41 | AC9 | Sports | Write AC9, Being the sponsor: a small brand's athlete programme, for Managing an Athlete's Career. |
| 42 | AC10 | Sports | Write AC10, Finding other sponsors for the athlete, for Managing an Athlete's Career. |
| 43 | AC11 | Sports | Write AC11, Closing and keeping a sponsor, for Managing an Athlete's Career. |
| 44 | AC12 | Sports | Write AC12, Contracts and image rights as questions, for Managing an Athlete's Career. |
| 45 | AC13 | Sports | Write AC13, Agents: the profession, the handover, and where your help stops, for Managing an Athlete's Career. |
| 46 | AC14 | Sports | Write AC14, The career alongside and after sport, for Managing an Athlete's Career. |
| 47 | AC15 | Sports | Write AC15, Capstone: the one-year career plan, for Managing an Athlete's Career. |
| 48 | DD-AC2 | Sports | Write DD-AC2, Deep dive: hard numbers, what the money is, for Managing an Athlete's Career. |
| 49 | DD-AC1 | Sports | Write DD-AC1, Deep dive: comparables, documented careers below the agency level, for Managing an Athlete's Career. |
| 50 | DD-AC3 | Sports | Write DD-AC3, Deep dive: Portugal, end to end, for Managing an Athlete's Career. |
| 51 | EG5 | Mythology | Write EG5, Unification and Narmer, for Egyptian history and mythology. |
| 52 | EG6 | Mythology | Write EG6, The first two dynasties, for Egyptian history and mythology. |
| 53 | EG7 | Mythology | Write EG7, Kingship: the idea that held three thousand years, for Egyptian history and mythology. |
| 54 | EG8 | Mythology | Write EG8, Djoser and the Third Dynasty, for Egyptian history and mythology. |
| 55 | EG9 | Mythology | Write EG9, The Fourth Dynasty: Sneferu to Menkaure, for Egyptian history and mythology. |
| 56 | EG10 | Mythology | Write EG10, The Fifth and Sixth Dynasties, for Egyptian history and mythology. |
| 57 | EG11 | Mythology | Write EG11, How the Old Kingdom worked, for Egyptian history and mythology. |
| 58 | EG12 | Mythology | Write EG12, The end of the Old Kingdom and the First Intermediate Period, for Egyptian history and mythology. |
| 59 | EG13 | Mythology | Write EG13, Reunification and the Twelfth Dynasty, for Egyptian history and mythology. |
| 60 | EG14 | Mythology | Write EG14, The Middle Kingdom state: forts, towns and foreigners, for Egyptian history and mythology. |
| 61 | EG15 | Mythology | Write EG15, The classical literature, for Egyptian history and mythology. |
| 62 | EG16 | Mythology | Write EG16, The Second Intermediate Period, for Egyptian history and mythology. |
| 63 | EG17 | Mythology | Write EG17, Ahmose and the making of the New Kingdom, for Egyptian history and mythology. |
| 64 | EG18 | Mythology | Write EG18, Hatshepsut, for Egyptian history and mythology. |
| 65 | EG19 | Mythology | Write EG19, Thutmose III and the empire, for Egyptian history and mythology. |
| 66 | EG20 | Mythology | Write EG20, Amenhotep III: Egypt at its height, for Egyptian history and mythology. |
| 67 | EG21 | Mythology | Write EG21, Akhenaten to Horemheb: the core account, for Egyptian history and mythology. |
| 68 | EG22 | Mythology | Write EG22, Seti I and Ramesses II, for Egyptian history and mythology. |
| 69 | EG23 | Mythology | Write EG23, Merneptah, the Libyans and the Exodus question, for Egyptian history and mythology. |
| 70 | EG24 | Mythology | Write EG24, Ramesses III and the Sea Peoples, for Egyptian history and mythology. |
| 71 | EG25 | Mythology | Write EG25, Deir el-Medina, for Egyptian history and mythology. |
| 72 | EG26 | Mythology | Write EG26, The end of the New Kingdom, for Egyptian history and mythology. |
| 73 | EG27 | Mythology | Write EG27, The Third Intermediate Period, for Egyptian history and mythology. |
| 74 | EG28 | Mythology | Write EG28, Kush and the Twenty-fifth Dynasty, for Egyptian history and mythology. |
| 75 | EG29 | Mythology | Write EG29, The Saite renaissance, for Egyptian history and mythology. |
| 76 | EG30 | Mythology | Write EG30, Persian Egypt and the last native kings, for Egyptian history and mythology. |
| 77 | EG31 | Mythology | Write EG31, Herodotus in Egypt: Book 2 as a source, for Egyptian history and mythology. |
| 78 | EG32 | Mythology | Write EG32, The Ptolemies from the Egyptian side, for Egyptian history and mythology. |
| 79 | EG33 | Mythology | Write EG33, Two cultures in one country, for Egyptian history and mythology. |
| 80 | EG34 | Mythology | Write EG34, Cleopatra VII and the Roman conquest, for Egyptian history and mythology. |
| 81 | EG35 | Mythology | Write EG35, Roman Egypt and the end of the old religion, for Egyptian history and mythology. |
| 82 | EG36 | Mythology | Write EG36, What Egyptian religion was, for Egyptian history and mythology. |
| 83 | EG37 | Mythology | Write EG37, The cosmogonies, for Egyptian history and mythology. |
| 84 | EG38 | Mythology | Write EG38, The gods: a field guide, for Egyptian history and mythology. |
| 85 | EG39 | Mythology | Write EG39, Osiris, Isis, Seth and Horus, for Egyptian history and mythology. |
| 86 | EG40 | Mythology | Write EG40, The sun's journey and the myths of Re, for Egyptian history and mythology. |
| 87 | EG41 | Mythology | Write EG41, Ma'at, for Egyptian history and mythology. |
| 88 | EG42 | Mythology | Write EG42, The person and the dead, for Egyptian history and mythology. |
| 89 | EG43 | Mythology | Write EG43, Mummification, for Egyptian history and mythology. |
| 90 | EG44 | Mythology | Write EG44, The afterlife: judgement and the Field of Reeds, for Egyptian history and mythology. |
| 91 | EG45 | Mythology | Write EG45, Tombs, for Egyptian history and mythology. |
| 92 | EG46 | Mythology | Write EG46, Tutankhamun's tomb, for Egyptian history and mythology. |
| 93 | EG47 | Mythology | Write EG47, The temple: the house of the god, for Egyptian history and mythology. |
| 94 | EG48 | Mythology | Write EG48, Priests and the god's estate, for Egyptian history and mythology. |
| 95 | EG49 | Mythology | Write EG49, Personal religion and magic, for Egyptian history and mythology. |
| 96 | EG50 | Mythology | Write EG50, Family, women, law and work, for Egyptian history and mythology. |
| 97 | EG51 | Mythology | Write EG51, Grain, beer and the economy, for Egyptian history and mythology. |
| 98 | EG52 | Mythology | Write EG52, Number, sky and body: Egyptian knowledge, for Egyptian history and mythology. |
| 99 | EG53 | Mythology | Write EG53, The scripts and the decipherment, for Egyptian history and mythology. |
| 100 | EG54 | Mythology | Write EG54, Reading a cartouche, for Egyptian history and mythology. |
| 101 | EG55 | Mythology | Write EG55, Reading Egyptian art, a site and a museum, for Egyptian history and mythology. |
| 102 | EG56 | Mythology | Write EG56, Reception: how Egypt reached you, for Egyptian history and mythology. |
| 103 | EG57 | Mythology | Write EG57, Capstone: the whole thing in one sitting, for Egyptian history and mythology. |
| 104 | DD-EG1 | Mythology | Write DD-EG1, From mastaba to true pyramid, for Egyptian history and mythology. |
| 105 | DD-EG2 | Mythology | Write DD-EG2, Quarry, river and harbour, for Egyptian history and mythology. |
| 106 | DD-EG3 | Mythology | Write DD-EG3, Raising the stone: ramps and their rivals, for Egyptian history and mythology. |
| 107 | DD-EG4 | Mythology | Write DD-EG4, Who built them: the workers' town, for Egyptian history and mythology. |
| 108 | DD-EG5 | Mythology | Write DD-EG5, Inside the Great Pyramid, for Egyptian history and mythology. |
| 109 | DD-EG6 | Mythology | Write DD-EG6, The complex and its meaning, for Egyptian history and mythology. |
| 110 | DD-EG7 | Mythology | Write DD-EG7, After Giza, and what is still unknown, for Egyptian history and mythology. |
| 111 | DD-EG8 | Mythology | Write DD-EG8, Before the break: Amenhotep III and the sun, for Egyptian history and mythology. |
| 112 | DD-EG9 | Mythology | Write DD-EG9, The revolution year by year, for Egyptian history and mythology. |
| 113 | DD-EG10 | Mythology | Write DD-EG10, The theology of the Aten, for Egyptian history and mythology. |
| 114 | DD-EG11 | Mythology | Write DD-EG11, Akhetaten: the city, for Egyptian history and mythology. |
| 115 | DD-EG12 | Mythology | Write DD-EG12, The Amarna letters, for Egyptian history and mythology. |
| 116 | DD-EG13 | Mythology | Write DD-EG13, Art, Nefertiti and the succession puzzle, for Egyptian history and mythology. |
| 117 | DD-EG14 | Mythology | Write DD-EG14, Aftermath and afterlives, for Egyptian history and mythology. |
| 118 | DD-EG15 | Mythology | Write DD-EG15, The Pyramid Texts, for Egyptian history and mythology. |
| 119 | DD-EG16 | Mythology | Write DD-EG16, The Coffin Texts, for Egyptian history and mythology. |
| 120 | DD-EG17 | Mythology | Write DD-EG17, The Book of the Dead: how it was made, for Egyptian history and mythology. |
| 121 | DD-EG18 | Mythology | Write DD-EG18, The Book of the Dead: reading it, for Egyptian history and mythology. |
| 122 | DD-EG19 | Mythology | Write DD-EG19, The books of the netherworld, for Egyptian history and mythology. |
| 123 | DD-EG20 | Mythology | Write DD-EG20, The last afterlife texts, for Egyptian history and mythology. |
| 124 | DD-EG21 | Mythology | Write DD-EG21, What the Egyptians expected of death: the synthesis, for Egyptian history and mythology. |
| 125 | PE6 | Mythology | Write PE6, Anshan, the Teispids and the young Cyrus, for Persian history and mythology. |
| 126 | PE7 | Mythology | Write PE7, Cyrus: Media, Lydia and Babylon, for Persian history and mythology. |
| 127 | PE8 | Mythology | Write PE8, The Cyrus Cylinder and the Cyrus of tradition, for Persian history and mythology. |
| 128 | PE9 | Mythology | Write PE9, Cambyses and Egypt, for Persian history and mythology. |
| 129 | PE10 | Mythology | Write PE10, Darius and Bisotun, for Persian history and mythology. |
| 130 | PE11 | Mythology | Write PE11, Darius's empire in action, for Persian history and mythology. |
| 131 | PE12 | Mythology | Write PE12, Kingship and royal ideology, for Persian history and mythology. |
| 132 | PE13 | Mythology | Write PE13, The royal cities: Pasargadae, Susa, Persepolis, Ecbatana, Babylon, for Persian history and mythology. |
| 133 | PE14 | Mythology | Write PE14, The Persepolis archives: an empire in rations, for Persian history and mythology. |
| 134 | PE15 | Mythology | Write PE15, Satraps, roads, tribute and the army, for Persian history and mythology. |
| 135 | PE16 | Mythology | Write PE16, The peoples of the empire, for Persian history and mythology. |
| 136 | PE17 | Mythology | Write PE17, Court, women and household, for Persian history and mythology. |
| 137 | PE18 | Mythology | Write PE18, The Greek writers on Persia, for Persian history and mythology. |
| 138 | PE19 | Mythology | Write PE19, The Greek wars from the Persian side, for Persian history and mythology. |
| 139 | PE20 | Mythology | Write PE20, Xerxes, for Persian history and mythology. |
| 140 | PE21 | Mythology | Write PE21, Artaxerxes I to Artaxerxes II, for Persian history and mythology. |
| 141 | PE22 | Mythology | Write PE22, The last Achaemenids and Alexander, for Persian history and mythology. |
| 142 | PE23 | Mythology | Write PE23, Seleucid Iran and the kings of Persis, for Persian history and mythology. |
| 143 | PE24 | Mythology | Write PE24, The rise of the Arsacids, for Persian history and mythology. |
| 144 | PE25 | Mythology | Write PE25, Parthia and Rome, for Persian history and mythology. |
| 145 | PE26 | Mythology | Write PE26, The Parthian state and its culture, for Persian history and mythology. |
| 146 | PE27 | Mythology | Write PE27, Ardashir and the making of the Sasanian state, for Persian history and mythology. |
| 147 | PE28 | Mythology | Write PE28, Shapur I: Rome, the captives and the great inscription, for Persian history and mythology. |
| 148 | PE29 | Mythology | Write PE29, Kerdir, Mani and the religion of the state, for Persian history and mythology. |
| 149 | PE30 | Mythology | Write PE30, The fourth and fifth centuries: Shapur II to Peroz, for Persian history and mythology. |
| 150 | PE31 | Mythology | Write PE31, Kavad, Mazdak and Khosrow I, for Persian history and mythology. |
| 151 | PE32 | Mythology | Write PE32, Khosrow II and the last great war, for Persian history and mythology. |
| 152 | PE33 | Mythology | Write PE33, The Arab conquest and the end of the empire, for Persian history and mythology. |
| 153 | PE34 | Mythology | Write PE34, Sasanian society and court culture, for Persian history and mythology. |
| 154 | PE35 | Mythology | Write PE35, Zarathustra: the man and the problem of his date, for Persian history and mythology. |
| 155 | PE36 | Mythology | Write PE36, The Avesta: what it is and how it reached us, for Persian history and mythology. |
| 156 | PE37 | Mythology | Write PE37, The Gathas, for Persian history and mythology. |
| 157 | PE38 | Mythology | Write PE38, The divine beings: Ahura Mazda, the Amesha Spentas and the yazatas, for Persian history and mythology. |
| 158 | PE39 | Mythology | Write PE39, Cosmos: creation, the two spirits and the world-year, for Persian history and mythology. |
| 159 | PE40 | Mythology | Write PE40, Death, judgement and the end of the world, for Persian history and mythology. |
| 160 | PE41 | Mythology | Write PE41, Practice: fire, purity, priests and the dead, for Persian history and mythology. |
| 161 | PE42 | Mythology | Write PE42, Were the Achaemenids Zoroastrians?, for Persian history and mythology. |
| 162 | PE43 | Mythology | Write PE43, The rivals: Zurvan, Mani and Mazdak, for Persian history and mythology. |
| 163 | PE44 | Mythology | Write PE44, The Pahlavi books and the survival of the religion, for Persian history and mythology. |
| 164 | PE45 | Mythology | Write PE45, The first kings: Gayomart to Jamshid, Zahhak and Feridun, for Persian history and mythology. |
| 165 | PE46 | Mythology | Write PE46, The Kayanians and the wars with Turan, for Persian history and mythology. |
| 166 | PE47 | Mythology | Write PE47, Rostam and the Sistan cycle, for Persian history and mythology. |
| 167 | PE48 | Mythology | Write PE48, From the Book of Lords to Ferdowsi, for Persian history and mythology. |
| 168 | PE49 | Mythology | Write PE49, The Shahnameh as history, for Persian history and mythology. |
| 169 | PE50 | Mythology | Write PE50, The scripts and the decipherment, for Persian history and mythology. |
| 170 | PE51 | Mythology | Write PE51, Reading Persian art, a site and a museum, for Persian history and mythology. |
| 171 | PE52 | Mythology | Write PE52, Reception: how Persia reached you, for Persian history and mythology. |
| 172 | PE53 | Mythology | Write PE53, Capstone: the whole thing in one sitting, for Persian history and mythology. |
| 173 | DD-PE1 | Mythology | Write DD-PE1, The terrace and how it was built, for Persian history and mythology. |
| 174 | DD-PE2 | Mythology | Write DD-PE2, The Apadana and its reliefs, for Persian history and mythology. |
| 175 | DD-PE3 | Mythology | Write DD-PE3, The palaces, the Treasury and the tombs, for Persian history and mythology. |
| 176 | DD-PE4 | Mythology | Write DD-PE4, The archives in depth, for Persian history and mythology. |
| 177 | DD-PE5 | Mythology | Write DD-PE5, The burning, for Persian history and mythology. |
| 178 | DD-PE6 | Mythology | Write DD-PE6, Rediscovery, excavation and what is still unknown: the synthesis, for Persian history and mythology. |
| 179 | DD-PE7 | Mythology | Write DD-PE7, The poem as a made thing, for Persian history and mythology. |
| 180 | DD-PE8 | Mythology | Write DD-PE8, Zahhak, Kaveh and Feridun, read closely, for Persian history and mythology. |
| 181 | DD-PE9 | Mythology | Write DD-PE9, Rostam and Sohrab, read closely, for Persian history and mythology. |
| 182 | DD-PE10 | Mythology | Write DD-PE10, Siyavash, read closely, for Persian history and mythology. |
| 183 | DD-PE11 | Mythology | Write DD-PE11, Rostam and Esfandiyar, read closely, for Persian history and mythology. |
| 184 | DD-PE12 | Mythology | Write DD-PE12, The Shahnameh after Ferdowsi: the synthesis, for Persian history and mythology. |
| 185 | NS5 | Mythology | Write NS5, The Migration and Vendel periods, for Viking and Norse history and mythology. |
| 186 | NS6 | Mythology | Write NS6, Runes, for Viking and Norse history and mythology. |
| 187 | NS7 | Mythology | Write NS7, Why the Viking Age happened, for Viking and Norse history and mythology. |
| 188 | NS8 | Mythology | Write NS8, Ships and seafaring, for Viking and Norse history and mythology. |
| 189 | NS9 | Mythology | Write NS9, The first raids: Britain and Ireland to 850, for Viking and Norse history and mythology. |
| 190 | NS10 | Mythology | Write NS10, Francia and the Continent, for Viking and Norse history and mythology. |
| 191 | NS11 | Mythology | Write NS11, The Great Army and the Danelaw, for Viking and Norse history and mythology. |
| 192 | NS12 | Mythology | Write NS12, Ireland, Scotland and the Isles, for Viking and Norse history and mythology. |
| 193 | NS13 | Mythology | Write NS13, The Rus and the eastern roads, for Viking and Norse history and mythology. |
| 194 | NS14 | Mythology | Write NS14, Byzantium, the Caliphate and the silver, for Viking and Norse history and mythology. |
| 195 | NS15 | Mythology | Write NS15, The North Atlantic: Faroe and Iceland, for Viking and Norse history and mythology. |
| 196 | NS16 | Mythology | Write NS16, Greenland and Vinland, for Viking and Norse history and mythology. |
| 197 | NS17 | Mythology | Write NS17, Kings, chieftains and the thing, for Viking and Norse history and mythology. |
| 198 | NS18 | Mythology | Write NS18, Farm, household and slavery, for Viking and Norse history and mythology. |
| 199 | NS19 | Mythology | Write NS19, Women and gender, for Viking and Norse history and mythology. |
| 200 | NS20 | Mythology | Write NS20, Towns and trade, for Viking and Norse history and mythology. |
| 201 | NS21 | Mythology | Write NS21, War: weapons, warriors and fortresses, for Viking and Norse history and mythology. |
| 202 | NS22 | Mythology | Write NS22, Art and craft, for Viking and Norse history and mythology. |
| 203 | NS23 | Mythology | Write NS23, Death and burial, for Viking and Norse history and mythology. |
| 204 | NS24 | Mythology | Write NS24, Denmark: Jelling and Harald Bluetooth, for Viking and Norse history and mythology. |
| 205 | NS25 | Mythology | Write NS25, Norway: from Harald Fairhair to Saint Olaf, for Viking and Norse history and mythology. |
| 206 | NS26 | Mythology | Write NS26, Sweden: Svear, Götar and the rune stones, for Viking and Norse history and mythology. |
| 207 | NS27 | Mythology | Write NS27, The conversion, for Viking and Norse history and mythology. |
| 208 | NS28 | Mythology | Write NS28, Cnut and the North Sea empire, for Viking and Norse history and mythology. |
| 209 | NS29 | Mythology | Write NS29, 1066 and the ends of the Viking Age, for Viking and Norse history and mythology. |
| 210 | NS30 | Mythology | Write NS30, Iceland: the commonwealth that wrote it down, for Viking and Norse history and mythology. |
| 211 | NS31 | Mythology | Write NS31, The Poetic Edda, for Viking and Norse history and mythology. |
| 212 | NS32 | Mythology | Write NS32, Skaldic poetry and the kenning, for Viking and Norse history and mythology. |
| 213 | NS33 | Mythology | Write NS33, Snorri Sturluson and the Prose Edda, for Viking and Norse history and mythology. |
| 214 | NS34 | Mythology | Write NS34, The sagas as sources, for Viking and Norse history and mythology. |
| 215 | NS35 | Mythology | Write NS35, The outside witnesses, for Viking and Norse history and mythology. |
| 216 | NS36 | Mythology | Write NS36, What Norse religion was, for Viking and Norse history and mythology. |
| 217 | NS37 | Mythology | Write NS37, Creation: Ginnungagap, Ymir and the first people, for Viking and Norse history and mythology. |
| 218 | NS38 | Mythology | Write NS38, Yggdrasil and the shape of the world, for Viking and Norse history and mythology. |
| 219 | NS39 | Mythology | Write NS39, Odin, for Viking and Norse history and mythology. |
| 220 | NS40 | Mythology | Write NS40, Thor, for Viking and Norse history and mythology. |
| 221 | NS41 | Mythology | Write NS41, Loki, for Viking and Norse history and mythology. |
| 222 | NS42 | Mythology | Write NS42, Freyr, Freyja, Njord and the Vanir, for Viking and Norse history and mythology. |
| 223 | NS43 | Mythology | Write NS43, The other gods and goddesses: a field guide, for Viking and Norse history and mythology. |
| 224 | NS44 | Mythology | Write NS44, Giants, dwarfs, elves, dísir, norns and valkyries, for Viking and Norse history and mythology. |
| 225 | NS45 | Mythology | Write NS45, The death of Baldr, for Viking and Norse history and mythology. |
| 226 | NS46 | Mythology | Write NS46, Ragnarok, for Viking and Norse history and mythology. |
| 227 | NS47 | Mythology | Write NS47, Cult: sacrifice, halls and sacred places, for Viking and Norse history and mythology. |
| 228 | NS48 | Mythology | Write NS48, Seiðr, magic and the Sámi neighbours, for Viking and Norse history and mythology. |
| 229 | NS49 | Mythology | Write NS49, Death and the afterlife, for Viking and Norse history and mythology. |
| 230 | NS50 | Mythology | Write NS50, Fate, honour and wisdom: the Hávamál and the heroic ethic, for Viking and Norse history and mythology. |
| 231 | NS51 | Mythology | Write NS51, Sigurd and the Volsungs, for Viking and Norse history and mythology. |
| 232 | NS52 | Mythology | Write NS52, The other heroes: Helgi, Völund, Starkad and Ragnar, for Viking and Norse history and mythology. |
| 233 | NS53 | Mythology | Write NS53, Reception: how the Vikings reached you, for Viking and Norse history and mythology. |
| 234 | NS54 | Mythology | Write NS54, Reading a rune stone, a site and a museum, for Viking and Norse history and mythology. |
| 235 | NS55 | Mythology | Write NS55, Capstone: the whole thing in one sitting, for Viking and Norse history and mythology. |
| 236 | DD-NS1 | Mythology | Write DD-NS1, Building a Viking ship, for Viking and Norse history and mythology. |
| 237 | DD-NS2 | Mythology | Write DD-NS2, Sailing and navigating, for Viking and Norse history and mythology. |
| 238 | DD-NS3 | Mythology | Write DD-NS3, Oseberg, for Viking and Norse history and mythology. |
| 239 | DD-NS4 | Mythology | Write DD-NS4, Gokstad, Tune, Ladby and the wider family, for Viking and Norse history and mythology. |
| 240 | DD-NS5 | Mythology | Write DD-NS5, Skuldelev, Roskilde and the ships that worked, for Viking and Norse history and mythology. |
| 241 | DD-NS6 | Mythology | Write DD-NS6, The ship in the mind: the synthesis, for Viking and Norse history and mythology. |
| 242 | DD-NS7 | Mythology | Write DD-NS7, How a saga works, for Viking and Norse history and mythology. |
| 243 | DD-NS8 | Mythology | Write DD-NS8, Egil's saga, read closely, for Viking and Norse history and mythology. |
| 244 | DD-NS9 | Mythology | Write DD-NS9, Njál's saga, read closely, for Viking and Norse history and mythology. |
| 245 | DD-NS10 | Mythology | Write DD-NS10, Laxdæla saga and Gísli's saga, read closely, for Viking and Norse history and mythology. |
| 246 | DD-NS11 | Mythology | Write DD-NS11, The Vinland sagas and Heimskringla, read as history, for Viking and Norse history and mythology. |
| 247 | DD-NS12 | Mythology | Write DD-NS12, What the sagas are evidence for: the synthesis, for Viking and Norse history and mythology. |
| 248 | CE5 | Mythology | Write CE5, Hallstatt: salt, princes and the Mediterranean, for Celtic history and mythology. |
| 249 | CE6 | Mythology | Write CE6, La Tène: the art and the warrior, for Celtic history and mythology. |
| 250 | CE7 | Mythology | Write CE7, The migrations: Italy, Rome, Delphi and Galatia, for Celtic history and mythology. |
| 251 | CE8 | Mythology | Write CE8, The Celts of Iberia, for Celtic history and mythology. |
| 252 | CE9 | Mythology | Write CE9, Oppida, coins and the late Iron Age, for Celtic history and mythology. |
| 253 | CE10 | Mythology | Write CE10, The Greek and Roman writers on the Celts, for Celtic history and mythology. |
| 254 | CE11 | Mythology | Write CE11, Gaul before Caesar, for Celtic history and mythology. |
| 255 | CE12 | Mythology | Write CE12, Caesar's war from the Gallic side, for Celtic history and mythology. |
| 256 | CE13 | Mythology | Write CE13, Roman Gaul and the long life of Gaulish, for Celtic history and mythology. |
| 257 | CE14 | Mythology | Write CE14, The druids: the core account, for Celtic history and mythology. |
| 258 | CE15 | Mythology | Write CE15, The gods and cult of Gaul and Britain, for Celtic history and mythology. |
| 259 | CE16 | Mythology | Write CE16, Iron Age Britain, for Celtic history and mythology. |
| 260 | CE17 | Mythology | Write CE17, The Roman conquest from the British side, for Celtic history and mythology. |
| 261 | CE18 | Mythology | Write CE18, Roman Britain and what stayed British, for Celtic history and mythology. |
| 262 | CE19 | Mythology | Write CE19, Iron Age Ireland, for Celtic history and mythology. |
| 263 | CE20 | Mythology | Write CE20, The Britons after Rome, for Celtic history and mythology. |
| 264 | CE21 | Mythology | Write CE21, Patrick and the conversion of Ireland, for Celtic history and mythology. |
| 265 | CE22 | Mythology | Write CE22, Early Irish society: kings, kin and law, for Celtic history and mythology. |
| 266 | CE23 | Mythology | Write CE23, Monasteries, manuscripts and the travellers, for Celtic history and mythology. |
| 267 | CE24 | Mythology | Write CE24, Wales to 1282, for Celtic history and mythology. |
| 268 | CE25 | Mythology | Write CE25, Cornwall, Brittany, Man and the Gaelic north, for Celtic history and mythology. |
| 269 | CE26 | Mythology | Write CE26, Vikings, Normans and the end of the old order, for Celtic history and mythology. |
| 270 | CE27 | Mythology | Write CE27, The Irish texts: manuscripts, dates and the nativist quarrel, for Celtic history and mythology. |
| 271 | CE28 | Mythology | Write CE28, The cycles and the kinds of tale, for Celtic history and mythology. |
| 272 | CE29 | Mythology | Write CE29, The Book of Invasions, for Celtic history and mythology. |
| 273 | CE30 | Mythology | Write CE30, The Tuatha Dé Danann and the battles of Mag Tuired, for Celtic history and mythology. |
| 274 | CE31 | Mythology | Write CE31, The gods of Ireland: a field guide, and whether they are gods, for Celtic history and mythology. |
| 275 | CE32 | Mythology | Write CE32, The síd and the Otherworld, for Celtic history and mythology. |
| 276 | CE33 | Mythology | Write CE33, Sovereignty and the sacred king, for Celtic history and mythology. |
| 277 | CE34 | Mythology | Write CE34, The year: Samain, Imbolc, Beltaine, Lugnasad, for Celtic history and mythology. |
| 278 | CE35 | Mythology | Write CE35, The Ulster Cycle: the court of Conchobar, for Celtic history and mythology. |
| 279 | CE36 | Mythology | Write CE36, Cú Chulainn, for Celtic history and mythology. |
| 280 | CE37 | Mythology | Write CE37, The Táin Bó Cúailnge: the core account, for Celtic history and mythology. |
| 281 | CE38 | Mythology | Write CE38, Kings, fate and madness: the Cycles of the Kings, for Celtic history and mythology. |
| 282 | CE39 | Mythology | Write CE39, Finn and the fíana, for Celtic history and mythology. |
| 283 | CE40 | Mythology | Write CE40, The Welsh texts: manuscripts and dates, for Celtic history and mythology. |
| 284 | CE41 | Mythology | Write CE41, The Four Branches of the Mabinogi, for Celtic history and mythology. |
| 285 | CE42 | Mythology | Write CE42, Culhwch, the dreams and the romances, for Celtic history and mythology. |
| 286 | CE43 | Mythology | Write CE43, Are there Welsh gods? The children of Dôn and of Llŷr, for Celtic history and mythology. |
| 287 | CE44 | Mythology | Write CE44, Taliesin, Aneirin and Myrddin: the early poetry, for Celtic history and mythology. |
| 288 | CE45 | Mythology | Write CE45, Arthur in the Celtic sources, for Celtic history and mythology. |
| 289 | CE46 | Mythology | Write CE46, Folklore and survival, for Celtic history and mythology. |
| 290 | CE47 | Mythology | Write CE47, Reception: how the Celts were made, for Celtic history and mythology. |
| 291 | CE48 | Mythology | Write CE48, Reading Celtic art, a site and a museum, for Celtic history and mythology. |
| 292 | CE49 | Mythology | Write CE49, Capstone: the whole thing in one sitting, for Celtic history and mythology. |
| 293 | DD-CE1 | Mythology | Write DD-CE1, The text and its makers, for Celtic history and mythology. |
| 294 | DD-CE2 | Mythology | Write DD-CE2, The fore-tales and the reasons for the war, for Celtic history and mythology. |
| 295 | DD-CE3 | Mythology | Write DD-CE3, The boyhood deeds and the fords, for Celtic history and mythology. |
| 296 | DD-CE4 | Mythology | Write DD-CE4, Fer Diad, for Celtic history and mythology. |
| 297 | DD-CE5 | Mythology | Write DD-CE5, Medb, Fergus and the women of the Táin, for Celtic history and mythology. |
| 298 | DD-CE6 | Mythology | Write DD-CE6, What the Táin is evidence for: the synthesis, for Celtic history and mythology. |
| 299 | DD-CE7 | Mythology | Write DD-CE7, Every ancient passage, in order, for Celtic history and mythology. |
| 300 | DD-CE8 | Mythology | Write DD-CE8, Caesar's druids against Posidonius's, for Celtic history and mythology. |
| 301 | DD-CE9 | Mythology | Write DD-CE9, The archaeology of ritual, for Celtic history and mythology. |
| 302 | DD-CE10 | Mythology | Write DD-CE10, The druids of Ireland and Wales, for Celtic history and mythology. |
| 303 | DD-CE11 | Mythology | Write DD-CE11, The druids since 1500, for Celtic history and mythology. |
| 304 | DD-CE12 | Mythology | Write DD-CE12, What can be said about the druids: the synthesis, for Celtic history and mythology. |

## Done

| Date | Code | Area | What happened |
|---|---|---|---|
| 2026-12-27 | PV-9 | Academy | A privacy page, reached from the foot of every page, says what the site collects: nothing. The fonts now come from the site itself. |
| 2026-12-27 | C-CE-LEN | Mythology | The first four modules of Celtic history are shorter, and a new reference page holds the evidence key, the places, the languages, the names and the anchor dates. |
| 2026-12-27 | C-NS-LEN | Mythology | The first four modules of Viking and Norse history are shorter, and a new reference page holds the evidence key, the names, the places, the king lists and the anchor dates. |
| 2026-12-26 | C-PE-LEN | Mythology | The first five modules of Persia are shorter, and a new reference page holds the evidence key, the outside observers, the names, the places, the king lists and the anchor dates. |
| 2026-12-26 | C-EG-LEN | Mythology | The first four modules of Egypt are shorter, and a new reference page holds the evidence key, the anchor dates and the gazetteer of places. |
| 2026-12-25 | LEARN-4 | Mythology | Egypt, Persia, Norse and Celts now grade their evidence by one shared key, and their home pages show the parts, a sentence for each unit and a timeline, as Greece and Rome do. |
| 2026-12-25 | SP-KEY | Sports | Sport Psychology for Coaches now says plainly how a consensus statement and a finding from another age group are graded. |
| 2026-12-25 | WA | Supply Chain | Warehouse Automation and Robotics is designed: ten core units and two deep dives, none written yet. |
| 2026-12-18 | S-HIST2 | Mythology | Egypt, Persia, Norse and Celts now show their modules grouped under their units, as Greece and Rome do. |
| 2026-12-13 | PE1 | Mythology | PE1, How we know anything: the sources and the evidence key, written. |
| 2026-12-13 | PE2 | Mythology | PE2, The land, the peoples and the names, written. |
| 2026-12-13 | PE3 | Mythology | PE3, The timeline spine and how the dates are made, written. |
| 2026-12-14 | PE4 | Mythology | PE4, Elam, written. |
| 2026-12-14 | PE5 | Mythology | PE5, The Iranians arrive: Indo-Iranians and the Medes, written. |
| 2026-12-13 | EG1 | Mythology | EG1, How we know anything: the sources and the evidence key, written: the first module of Egyptian history and mythology. |
| 2026-12-13 | EG2 | Mythology | EG2, The land: river, flood, desert and neighbours, written: the second module of Egyptian history and mythology. |
| 2026-12-13 | EG3 | Mythology | EG3, The timeline spine and how the dates are made, written: the third module of Egyptian history and mythology. |
| 2026-12-13 | EG4 | Mythology | EG4, Predynastic Egypt, written: the fourth module of Egyptian history and mythology. |
| 2026-12-13 | S-CE0 | Mythology | Celtic history and mythology, a new course, added: designed; 61 modules to write; England and Scotland are next in the History track. |
| 2026-12-13 | S-NS0 | Mythology | Viking and Norse history and mythology, a new course, added: designed; 67 modules to write; Celtic is next in the History track. |
| 2026-12-13 | S-PE0 | Mythology | Persian history and mythology, a new course, added: designed; 65 modules to write; Norse is still to come in the History track. |
| 2026-11-23 | S-EG0 | Mythology | Egyptian history and mythology, a new course, added: designed; 78 modules to write; Persia is still to come in the History track. |
| 2026-11-23 | S-AC0 | Sports | Managing an Athlete's Career, a new course, added: designed; 18 units to write; Running a Squad is still to come in the Sports track. |
| 2026-11-23 | S-AIE0 | Supply Chain | AI in Supply Chain Execution, a new course, added: designed; 14 units to write. |
| 2026-11-22 | S-SCP0 | Supply Chain | Supply Chain Planning for Product Teams, a new course, added: designed; 18 units to write. |
| 2026-11-22 | S-NAV2 | Academy | Academy now has its own layouts for desktop and tablet screens, with a sidebar, a top bar, wider homes and an outline beside each unit, the phone is unchanged, and the area names in the home's heading no longer overlap. |
| 2026-11-21 | S-NAV1 | Academy | Academy's back swipe now stays on the site, each area has its own home page with its courses, the menu has two levels, and every line drawing moves outward from its centre. |
| 2026-11-21 | DD-SP3 | Sports | DD-SP3, Deep dive: tuning out the noise, written; course SP complete. |
| 2026-11-21 | SCE1 | Supply Chain | SCE1, The map, the words and the evidence, written: the course's first unit, with the supply chain execution map, a glossary, and the key for grading evidence.
| 2026-11-21 | SCE2 | Supply Chain | SCE2, Inbound and storage, written: from the truck at the gate to stock in a location, with an inbound flow map for two fictional warehouses and a blank one to fill in. |
| 2026-11-24 | SCE3 | Supply Chain | SCE3, Outbound: release, pick, pack, ship, written: how an order is released, picked, packed and shipped, with a picking-method decision table, a worked case, an outbound flow map and blank templates of both. |
| 2026-11-24 | SCE4 | Supply Chain | SCE4, Inventory and control, written: the stock record and its attributes, holds and quarantine, the research on inventory record inaccuracy, counts, slotting, returns, traceability, one error followed through Corvane, with a cause tree, a count plan, templates and glossary lines. |
| 2026-11-24 | SCE5 | Supply Chain | SCE5, The floor: people, devices and machines, written: the five floor roles with measures, pace and conditions, devices as working conditions, labour standards, tracking and incentives, gamification as vendors describe it, conveyors, sorters and robots, WCS and WES, and common claim C3 set against Census data, with five role cards, a card template and glossary lines. |
| 2026-11-24 | SCE6 | Supply Chain | SCE6, The warehouse system as a product, written (search on): what a warehouse system is made of, the vendor types in an analyst evaluation and where customer size does and does not appear, hosting and upgrades, customisation and its cost, the 17 vendors in Gartner's 2022 evaluation given whole (the 2026 edition could not be opened), common claim C8 set against evidence, and a capability register with a worked mapping for the case warehouse, with three figures. |
| 2026-11-25 | SCE7 | Supply Chain | SCE7, Transportation in practice, written: who moves freight and how they are paid, one road shipment followed from plan to payment with the documents of each region, how truckload capacity is bought and why carriers refuse loads, what a transport system holds, and a shipment lifecycle map built for two fictional operations. |
| 2026-11-27 | SCE8 | Supply Chain | SCE8, The transport system as a product, written (search on): what an analyst evaluation asks of a transport system and who it counts as a customer, the neighbouring markets for visibility, freight bill checking and payment, and vehicle routing, the transport roles, what differs between a shipper and a logistics provider, how carriers are connected, the 16 vendors in Gartner's 2026 evaluation given whole, and common claim C11 on end-to-end visibility set against evidence, with five role cards, a shipper-versus-provider table, a capability map of 24 transport lines, templates and glossary lines. |
| 2026-11-27 | SCE9 | Supply Chain | SCE9, Order management, written (search on): where orders come from, how availability and the promise are made and go wrong, how a location is chosen, backorders, shipping from a store, changes, returns, the roles, the analyst definition and dated vendor list for distributed order management, and Halvern's order line placed on the lifecycle. |
| 2026-11-28 | SCE10 | Supply Chain | SCE10, The seams, written: the handoffs between the order, warehouse and transport systems and finance, one by one, with what crosses each, which system owns each fact, how each fails, and the argument over buying all of them from one vendor; with a system-of-record table and a handoff failure catalogue. |
| 2026-11-28 | SCE14 | Supply Chain | SCE14 Implementers and administrators filed: eight phases, configuration against customisation, upgrades, the implementer and administrator as users; C7 left untested; quality review F151 run |
| 2026-11-28 | SCE13 | Supply Chain | SCE13 Users by role filed: thirteen role cards, nine conflicts, workarounds and mandated use; quality review F150 run |
| 2026-11-28 | SCE12 | Supply Chain | SCE12, The sale, written (search on): the eight stages of a selection from trigger to contract, what decides each and what each cannot show, how analyst and review-site pages, references and the scripted demonstration are used and graded; closes with a stage sheet built for the fictional operation Corvane, then the sheet as a template |
| 2026-11-28 | SCE11 | Supply Chain | SCE11, The buying committee, written (search on): how the buying-centre idea from the marketing literature applies to order, warehouse and transport software, with its age and setting stated, the seven roles in a selection one by one, how the room differs by kind of company, the users who are not in the room, and what public sources cannot show; closes with a buyer card for each committee role for the two fictional operations, then the card as a template. |
| 2026-11-19 | S-SCE0 | Supply Chain | Supply Chain Execution for Product Teams, a new course, added: 20 units to write; four more courses listed as coming soon in the Supply Chain track. |
| 2026-11-19 | S-SPORTS | Sports | The Coaching area is renamed Sports, and lists two courses to come: Running a Squad, and Managing an Athlete's Career. |
| 2026-11-19 | DD-SP2 | Sports | DD-SP2, Deep dive: weight, body and who decides, written; SP3, SP6 and DD-SP1 were also corrected. |
| 2026-11-19 | DD-SP1 | Sports | DD-SP1, Deep dive: the coach's line with minors, written; SP2, SP9 and SP10 were also corrected. |
| 2026-11-19 | SP10 | Sports | SP10, The season plan, written. |
| 2026-11-18 | SP9 | Sports | SP9, Wellbeing, red flags and referral, written; SP1 and SP8 were also corrected. |
| 2026-11-18 | SP8 | Sports | SP8, Competition day, written. |
| 2026-11-18 | SP7 | Sports | SP7, Reading and responding to an athlete, written; SP2, SP3, SP5 and SP6 were also corrected. |
| 2026-11-18 | SP6 | Sports | SP6, Training under pressure, written; SP1, SP3 and SP5 were also corrected. |
| 2026-11-18 | SP5 | Sports | SP5, The cognitive-behavioural toolkit, written; SP1 to SP3 were also corrected. |
| 2026-11-18 | SP4 | Sports | SP4, Anxiety, arousal and performing under pressure, written; SP1 to SP3 were also corrected and reviewed again. |
| 2026-11-17 | R-SP1 | Sports | SP1 to SP3 reviewed and corrected. |
| 2026-11-17 | SP3 | Sports | SP3, Motivation and the climate you create, written. |
| 2026-11-17 | SP2 | Sports | SP2, The developing athlete, 10 to 25, written; five Building with AI units also had remaining statements about how Academy was built corrected. |
| 2026-11-17 | SP1 | Sports | SP1, What a coach can do, and how to tell evidence from noise, written; the Building with AI units also gained the facts about how Academy was built that they had been missing. |
| 2026-11-17 | S-BW | AI | The unit plans of Building with AI were brought in line with what was written, three units were corrected, and the record of how Academy was built gained the facts the units had asked for. |
| 2026-11-16 | H-4 | Academy | Every timeline now draws its periods on the axis with their years, figure keys sit under their figures and match their colours, and one dating in the Greek course was corrected. |
| 2026-11-16 | G-R | Academy | The pages of the two public courses, PB and BW, now show their object pictures. |
| 2026-11-16 | S-SP0 | Sports | Sport Psychology for Coaches, a new course, added: 13 units to write. |
| 2026-11-16 | DD-BW3 | AI | DD-BW3, the deep dive in which the reader reviews their own usage, written; course BW complete. |
| 2026-11-16 | DD-BW2 | AI | DD-BW2, Deep dive: one project, with its numbers, written. |
| 2026-11-16 | DD-BW1 | AI | DD-BW1, Deep dive: how the best practitioners work, written. |
| 2026-11-16 | BW10 | AI | BW10, Cost, limits, privacy, written. |
| 2026-11-15 | BW1 | AI | BW1, Mental model, written. |
| 2026-11-15 | BW2 | AI | BW2, Choosing the model and the effort, written. |
| 2026-11-15 | BW3 | AI | BW3, Briefing: prompts that hold up, written. |
| 2026-11-15 | BW4 | AI | BW4, Context engineering, written. |
| 2026-11-15 | BW5 | AI | BW5, Specifying a project, written. |
| 2026-11-16 | BW6 | AI | BW6, Research and verification, written. |
| 2026-11-16 | BW7 | AI | BW7, Pipelines: raw material to finished output, written. |
| 2026-11-16 | BW8 | AI | BW8, Skills and automation, written. |
| 2026-11-16 | BW9 | AI | BW9, Agents, written. |
| 2026-10-22 | G0–9 | Mythology | The Greece syllabus set out, then its core written: fifty reports from the sources and the geography, through myth, history, religion and art, to a final exam. |
| 2026-10-22 | G10 | Mythology | Greece gains its first deep dive, the Trojan War, in twelve reports. |
| 2026-10-24 | G11 | Mythology | Greece gains a second deep dive, Alexander, in eight reports. |
| 2026-10-24 | PM | Mythology | The project becomes Personal Mythology, a journey through the myths and histories of many cultures, with Greece as course 1 and nine more planned. |
| 2026-10-24 | R0–3 | Mythology | Rome begins: its syllabus, its own course home, and units 0 to 3 (the sources, Italy before Rome, the gods, the early Republic), nineteen reports. |
| 2026-10-24 | R4 | Mythology | Rome unit 4 written: Carthage and the Mediterranean, five reports. |
| 2026-10-24 | R5–6 | Mythology | Rome units 5 and 6 written, the fall of the Republic and Augustus, and every cross-reference between the Rome reports checked. |
| 2026-10-25 | R7 | Mythology | Philosophy deep dives added to both syllabi; Rome unit 7, the Principate, written; every Rome report so far read again and corrected. |
| 2026-10-25 | G12 | Mythology | Greece complete: its third deep dive, Greek philosophy, in eight reports, brings it to 78. |
| 2026-10-25 | R8–10 | Mythology | Rome units 8 to 10 written: crisis and the late empire, law, army and daily life, literature and art, and the final exam. |
| 2026-10-25 | R11, R13 | Mythology | Rome's first deep dive, the fall of the Republic, begins with its first two reports, and its philosophy deep dive with two more. |
| 2026-10-27 | K10 | Mythology | Every Greek and Rome report gains its own list of sources, ancient passages and modern works in full; the Greek deep-dive reports read again against the course's standard and their slips corrected. |
| 2026-10-30 | N4 | Mythology | Figures added to the Rome reports: timelines, comparisons, family trees and steps drawn from each report's own text. |
| 2026-10-30 | N5 | Mythology | Figures added to the Greek reports in the same way, and the facts found wrong while drawing them corrected in both courses. |
| 2026-11-01 | R11 | Mythology | Rome's deep dive on the fall of the Republic continues: politics in the street, women, Cicero's letters, and Caesar in Gaul. |
| 2026-11-01 | R11–13 | Mythology | Rome complete, 79 reports: the Ides of March, why the Republic fell, the deep dive on the Aeneid, and the Stoics through Marcus Aurelius. |
| 2026-10-28 | A9 | Marketing | A9, What to expect: benchmarks, written again from its brief, with a figure drawn from its own data. |
| 2026-10-28 | A2 | Marketing | A2, Audience and platform economics, written again from its brief, with a figure drawn from its own data. |
| 2026-10-28 | A6 | Marketing | A6, How growth works, per platform, written again from its brief. |
| 2026-10-29 | A1 | Marketing | A1, Positioning: the journey as a format, written; its section on two vlog episodes rebuilt from the episodes themselves. |
| 2026-10-29 | A3 | Marketing | A3, The journey system, written. |
| 2026-10-29 | A4 | Marketing | A4, Voice, disclosure and the record, written. |
| 2026-10-30 | N3 | Marketing | Figures added to every course A unit written so far. |
| 2026-11-01 | A5 | Marketing | A5, Production craft, written. |
| 2026-11-02 | A7 | Marketing | A7, Monetisation, written: an integration plan and a revenue model in three scenarios. |
| 2026-11-02 | A8 | Marketing | A8, Legal, tax, time, written, with a register of every constraint and who confirms it. |
| 2026-11-02 | DD-A1 | Marketing | Deep dive: five creators who did this, written. |
| 2026-11-02 | DD-A2 | Marketing | Deep dive: the exit math, written; course A complete. |
| 2026-11-11 | G-0 | Marketing | Course PB, Building a Personal Brand on Instagram and YouTube, created for any reader from course A: twelve units, each with its brief. |
| 2026-11-12 | PB1 | Marketing | PB1, What to expect: odds, timeline, cost, written. |
| 2026-11-12 | PB2 | Marketing | PB2, Positioning: the sentence a stranger can repeat, written. |
| 2026-11-12 | PB3 | Marketing | PB3, Audience and the two platforms, written. |
| 2026-11-12 | PB4 | Marketing | PB4, The content system, written. |
| 2026-11-12 | S-PB1 | Marketing | Course PB's plan reviewed after four units: three later briefs changed and the case study's facts corrected. |
| 2026-11-12 | PB5 | Marketing | PB5, Production craft with a phone, written. |
| 2026-11-12 | PB6 | Marketing | PB6, How YouTube growth works, written. |
| 2026-11-12 | PB7 | Marketing | PB7, How Instagram growth works, written. |
| 2026-11-13 | PB8 | Marketing | PB8, Voice, disclosure and the rules, written, with the rules of the case study's home country. |
| 2026-11-13 | PB9 | Marketing | PB9, Monetisation: what pays at each audience size, written. |
| 2026-11-13 | PB10 | Marketing | PB10, Read your numbers: the quarterly review, written. |
| 2026-11-13 | DD-PB1 | Marketing | Deep dive: creators who did this, written: six creators read against the course's rules. |
| 2026-11-14 | DD-PB2 | Marketing | Deep dive: the quit-your-job math, written; course PB complete, and its twelve units then corrected in 103 places against their sources. |
| 2026-10-28 | B1 | AI | B1, Mental model, written. |
| 2026-10-28 | B2 | AI | B2, Choosing the model, written, with a figure drawn from its own data. |
| 2026-10-28 | DD-B3 | AI | Course B gains a third deep dive, on how the best practitioners use the tool, and is renamed Using AI to Build a Brand. |
| 2026-10-29 | B3 | AI | B3, Prompting that holds up, written, with a library of ten templates. |
| 2026-10-29 | B4 | AI | B4, Context engineering, written. |
| 2026-10-29 | DD-B3 | AI | Deep dive: how the best practitioners use the tool, written. |
| 2026-10-29 | B5 | AI | B5, Skills and automation, written. |
| 2026-10-30 | N3 | AI | Figures added to every course B unit written so far. |
| 2026-11-01 | B7 | AI | B7, Content pipeline, written. |
| 2026-11-02 | B6 | AI | B6, Research and verification, written. |
| 2026-11-02 | B8 | AI | B8, Cost, limits, hygiene, written. |
| 2026-11-02 | DD-B1 | AI | Deep dive: agents, written. |
| 2026-11-02 | DD-B2 | AI | Deep dive: his unknown unknowns, written; course B complete. |
| 2026-11-11 | G-0 | AI | Course BW, Building with AI, created for any reader from course B: thirteen units, each with its brief. |
| 2026-10-29 | U-0 | UX | The User Experience area opens with course IA, Information Architecture, written for designers around one fictional benefits platform. |
| 2026-10-29 | V1 | UX | Seven new kinds of figure for course IA: site maps, object maps, decision trees, matrices, state diagrams, swimlanes and wireflows. |
| 2026-10-30 | IA1 | UX | IA1, What information architecture is, and where it sits, written. |
| 2026-10-30 | IA2 | UX | IA2, The shapes IA takes: the artefact catalogue and the course notation, written. |
| 2026-11-03 | S-1 | UX | Course IA's plan reviewed: every unit now states its aim, what it takes from earlier units and what it gives to later ones. |
| 2026-11-03 | IA3 | UX | IA3, How people find and understand things, written. |
| 2026-11-03 | IA4 | UX | IA4, Organisation systems: schemes, structures, objects, taxonomies, written. |
| 2026-11-03 | IA5 | UX | IA5, Level 1: the sales and product website, written. |
| 2026-11-03 | IA6 | UX | IA6, Level 2: the client app, written. |
| 2026-11-03 | IA7 | UX | IA7, Level 3: the backoffice, written. |
| 2026-11-09 | IA8 | UX | IA8, Level 4: the system map, written. |
| 2026-11-09 | IA9 | UX | IA9, IA in the product development lifecycle, written. |
| 2026-11-09 | IA10 | UX | IA10, Touchpoints: what each part of the business needs from the IA, written. |
| 2026-11-10 | IA11 | UX | IA11, Validating an IA: evidence, methods, numbers, written. |
| 2026-11-10 | IA12 | UX | IA12, When the inputs are missing: building the backbone anyway, written. |
| 2026-11-10 | DD-IA1 | UX | Deep dive: five information architectures read closely, written. |
| 2026-11-10 | DD-IA2 | UX | Deep dive: what IA costs and returns, written. |
| 2026-11-10 | DD-IA3 | UX | Deep dive: taxonomy and governance at scale, written; course IA complete. |
| 2026-10-23 | K1 | Academy | The first site: a phone layout with arrows and a slide-out contents drawer, a light theme, and a home that opens on Continue. |
| 2026-10-24 | K2 | Academy | The site holds more than one course, and its pages fit a phone at normal scale. |
| 2026-10-25 | K7 | Academy | A Changelog page added, one card per work session. |
| 2026-10-27 | K11 | Academy | The site moves onto the project's shared visual theme. |
| 2026-10-28 | A1 | Academy | The site becomes Academy, one site for every course, also published on GitHub Pages. |
| 2026-10-28 | P11 | Academy | Layouts for tablet and desktop: a wider column, and from desktop width a sidebar that stays open. |
| 2026-10-28 | A0 | Academy | Academy's home becomes a catalogue of the courses, grouped by area. |
| 2026-10-28 | A0 (2) | Academy | Academy can be read by anyone it is shared with: a breadcrumb trail on every page and a Start button on every course. |
| 2026-10-28 | A3 | Academy | Courses A and B move into Academy, each with its own home, reading pages, briefs and sources, and a Backlog page joins the site. |
| 2026-10-28 | A2 | Academy | Academy splits into a main page plus one file per report, loaded as it is read, so the site stays light. |
| 2026-10-28 | A4 | Academy | A page on how each course was built: who wrote each unit, how it was checked, and the method in force. |
| 2026-10-28 | A6 | Academy | The home opens on where the reader left off, with the newest units and the courses by area. |
| 2026-10-28 | A8 | Academy | A sharper visual theme, and figures drawn from data (timelines, comparisons, trees, steps), first on the Greece and Rome homes. |
| 2026-10-29 | P44 | Academy | New data figures (lines, bars, scatter plots, ranges) and figures that scroll in their own frame on a phone. |
| 2026-10-29 | P40 | Academy | Figures drawn in the site's own fonts and colours. |
| 2026-10-29 | P31 | Academy | Several units may be written in one working session, each by a fresh writer that sees only its brief and the units already filed. |
| 2026-10-30 | P41 | Academy | Figures become part of how every unit is written, wherever structure is the content. |
| 2026-10-30 | P55 | Academy | Figure labels that do not fit move aside or widen the drawing instead of being cut off, with eight hard cases on the Figure kinds page. |
| 2026-10-30 | P58 | Academy | Six drawing faults in the figures fixed, each with a hard case on the Figure kinds page. |
| 2026-11-01 | H-1 | Academy | A new reading layout: every unit and report opens on its scope and reads one section at a time, with a progress bar and a section menu. |
| 2026-11-01 | H-2 | Academy | Figures open on the drawing on a phone, timelines may name a century, and matrix columns fit their contents. |
| 2026-11-01 | P70 | Academy | A Greece-only edition of Academy, published on its own, and the Greek course as an e-book with every figure. |
| 2026-11-03 | P83 | Academy | Wide figures keep their labels in view while they scroll on a phone. |
| 2026-11-04 | P90 | Academy | A new home with a map of Academy, and a paper-like light theme in which every colour reads clearly. |
| 2026-11-04 | P91 | Academy | The home as a bookshelf of every unit, and a What's new page listing every unit and report by the day it was filed. |
| 2026-11-04 | P92 | Academy | The home opens on a contour map drawn from the words written in each area. |
| 2026-11-04 | P93 | Academy | Every contour drawing moves slowly, and contour maps join the course homes and What's new. |
| 2026-11-08 | P94 | Academy | Every section of every reading page ends on a small contour line drawn from its paragraphs. |
| 2026-11-08 | P95 | Academy | Object pictures: a library of outlines and three trial pages. |
| 2026-11-08 | P96 | Academy | Object pictures on 95 of the 187 reading pages, wherever the text discusses an object at length. |
| 2026-11-12 | P97 | Academy | Every comparison figure opens whole on a 320 or 390 px phone. |
| 2026-11-12 | P98 | Academy | Bar figures drawn at their own size on a 320 px phone, each value clear of the end of its bar. |
| 2026-11-15 | S-NOAUDIT | Academy | Periodic reviews of written units stopped, and their pages removed from the site. |
| 2026-11-15 | P112 | Academy | The project's working copies of the queue and this record brought up to date. |
| 2026-11-15 | S-PAGES | Academy | The Backlog and Changelog pages redrawn as this plain overview by area. |
| 2026-11-15 | S-BW1 | AI | The writing rules of the public AI course tightened before its first unit (honest source titles, quotations credited to the speaker, figures cited to the page that states them), the lesson carried back into course A, and the course's writing sessions made leaner. |
| 2026-11-23 | S-NEXT1 | Academy | A Coming next page lists every course still to be written or planned, grouped by how far along it is. |
| 2026-11-29 | SCE15 | Supply Chain | SCE15, Demo versus shift, written: the gap between the people who choose execution software and the people who use it, what the research found with its dates and settings, four kinds of feature and the demonstrations that show them, and a worked deliverable |
| 2026-11-29 | SCE18 | Supply Chain | SCE18, Capstone: one strategy memo, written: what a product strategy memo is for and who reads it, its seven parts and the earlier deliverable that fills each, how to mark what is sourced and what is assumed, how to write for a product leader and a sales leader at once, one full worked memo on a problem at the fashion retailer of the case, a blank template and a one-page checklist. |
| 2026-11-29 | SCE17 | Supply Chain | SCE17, Reading the field, written: four kinds of execution-software vendor and how the analysts' reports sort them, what each report can and cannot tell a product team, what the public record adds, a method for reading one capability at a time, and a worked competitor sheet for the case companies, a blank template and a glossary. |
| 2026-11-29 | SCE16 | Supply Chain | SCE16, Money, written: the lines a customer pays over an execution system's life, who is paid on each and when, what two listed vendors' yearly accounts and the public record show, what buyers report spending, switching costs, and a worked cost model for the case company, a blank template and a glossary. |
| 2026-11-29 | DD-SCE1 | Supply Chain | DD-SCE1, Deep dive: the logistics provider's business, written. |
| 2026-11-29 | DD-SCE2 | Supply Chain | DD-SCE2, Deep dive: peak and exceptions, written; the course Supply Chain Execution for Product Teams is complete, 20 of 20 units. |
| 2026-12-13 | NS1 | Mythology | NS1, How we know anything: the sources and the evidence key, written; it sets the seven-grade key every later Norse module uses. |
| 2026-12-13 | NS2 | Mythology | NS2, The lands, the sea, the peoples and the names, written; it fixes the English form of every Norse name the course uses. |
| 2026-12-13 | NS3 | Mythology | NS3, The timeline spine and how the dates are made, written; it fixes the date convention and the anchor-date table the rest of the course takes its dates from. |
| 2026-12-13 | NS4 | Mythology | NS4, The Bronze and early Iron Age north, written; Tacitus, the bog bodies and the weapon sacrifices as the first outside and ground evidence. |
| 2026-12-13 | CE1 | Mythology | CE1, How we know anything: three kinds of evidence and the evidence key, written: the first Celtic module and its evidence key.
| 2026-12-17 | CE2 | Mythology | CE2, The word Celt, the languages, the lands and the names, written: the usage of Celtic and the form of every name.
| 2026-12-17 | CE3 | Mythology | CE3, The timeline spine and how the dates are made, written: the date convention and the anchor-date table the rest of the course follows.
| 2026-12-17 | CE4 | Mythology | CE4, Where the Celtic languages came from, written: the ancient-DNA debate, the Celtic from the East model and the Tartessian question.
