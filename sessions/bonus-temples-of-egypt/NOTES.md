# Bonus: the temples of Egypt — planning notes

**Not published.** `_config.yml` excludes `sessions/*/NOTES.md` from the Jekyll
build, so this file is for whoever builds the session, not for the class.

## The request (2026-11-27)

David asked for a bonus session on the family's November 2026 trip (Jordan,
17–18 Nov; Egypt, 18–26 Nov). The Egyptian temples share Solomon's plan (outer
court, inner court, holy of holies), so compare Egyptian and Mesopotamian
temples with the tabernacle, Solomon's temple, the Second Temple, Ezekiel and
Revelation. "The meaning is in the differences between God's vision and the
pagan imitations, especially clearly subversive or counter-cultural elements."
Aim for 8–10 pages, each with images on top and a short section on their
significance. Start with plans (generated or found); then photos from the trip
album for the rest, with found or generated images for Israel's side.

How the handout frames "imitation": the plan is older than Egypt or Israel
(Exodus 25:40, Hebrews 8:5, Eden as the first sanctuary from Session 5), so
the likeness is expected and the differences carry the meaning. It does not
claim Egypt copied Israel; Egyptian temples are older than the tabernacle.

## The album

The shared Google Photos album "Jordan & Egypt" (1,085 items; the link is
David's, not in this public repo). It can be read without signing in: the
share page embeds the first 300 items, and the rest page in through the
`snAcKc` batchexecute RPC with the album id, page token and share key. Item
numbers below are the order by capture time (0000 = first).

| Items | Date | Where |
|---|---|---|
| 0000–0053 | 17 Nov | Petra (Siq, Treasury, Street of Facades, theatre, Royal Tombs) |
| 0054–0127 | 17 Nov | road to Wadi Rum; Wadi Rum camp |
| 0128–0162 | 18 Nov | Church of St John the Baptist and its crypt, Madaba (mosaics) |
| 0165–0340 | 19 Nov | Grand Egyptian Museum: Khufu's boat, grand staircase, Tutankhamun galleries (Anubis shrine 0282, canopic shrine 0284–0285, gilded shrine frames 0260–0261), stelae |
| 0341–0378 | 20 Nov | Saqqara: Djoser's complex (entrance colonnade 0346–0352), pyramid of Unas with the Pyramid Texts (0363–0371) |
| 0379–0489 | 20 Nov | Giza: pyramids, Sphinx, valley temple of Khafre (granite pillars 0457–0466) |
| 0490–0523 | 21 Nov | Coptic Cairo: Hanging Church (sanctuary screen and curtain 0497–0503), Abu Serga and the Holy Family crypt (0509–0519), Ben Ezra Synagogue (0522–0523) |
| 0527–0539 | 22 Nov | Colossi of Memnon |
| 0540–0590 | 22 Nov | Hatshepsut's temple, Deir el-Bahari (Osiride statues 0545–0546, passage and painted chapel 0568–0579) |
| 0591–0699 | 22 Nov | Valley of the Kings: Tutankhamun KV62, Seti I KV17, Ramesses I KV16, Ramesses III KV11, Ramesses IV KV2 |
| 0708–0763 | 23 Nov | Edfu: pylon (0709–0718), court (0719–0727), hypostyle (0729–0731), naos (0740–0742), outer ambulatory reliefs (0749–0763) |
| 0764–0870 | 24 Nov | Abu Simbel: Nefertari's temple (0765–0783), Great Temple façade (0784–0796), Kadesh reliefs (0799–0802), offering scenes (0805–0845), sanctuary (0855), smiting scenes (0866–0870) |
| 0878–0916 | 25 Nov | Philae: pylon, Nilometer (0895), 1885 British memorial inscription (0896–0897), crosses carved on columns (0902), Coptic altar and niche (0906–0907) |
| 0917–0944 | 25 Nov | Nubian village |
| 0971–0996 | 26 Nov | Esna lock |
| 0997–1041 | 26 Nov | Karnak: plan and site model (0999–1002), first pylon and ram sphinxes (1009–1017), hypostyle hall (1022–1030), obelisks (1031–1038) |
| 1042–1056 | 26 Nov | Luxor Temple by night: pylon and obelisk, Abu Haggag mosque (1045), colonnade, Roman imperial-cult chamber (1051–1053) |

The handout's photos are cropped (no faces) and exported at 1600 px with the
metadata stripped (the originals carry GPS). The exports are in `photos/`; the
crops are in `tools/temple-plans/`.

## Revisions (2026-11-27, later the same day)

David asked for three changes after reading the first version:

- **Page 10, the Coptic curtain.** Western readers need to know that the
  curtain is opened in worship: the priest draws it open at the Raising of
  Incense, with a prayer for mercy. Added to the text, with the sources on the
  source sheet.
- **Page 6, the king who worships himself.** Album item 0818 (Abu Simbel, side
  room V off the great hall: Ramesses kneels with wine before the deified
  Ramesses; Porter–Moss VII scenes 67–68) replaced the Edfu naos. David's
  framing: Egypt's temples, in the end, centre on the king worshipping himself
  and making his subjects fall in line; Israel worships the unseen, unnameable
  Other, and its priests carve God's creatures, never God or king, because every
  human being is God's image and only God is worshipped. (Item 0853, which looks
  similar, is the king offering flowers to Ptah in a kiosk, Porter–Moss scene
  108: not the self-offering.) A visitor's arm covered the left edge of 0818;
  at David's request Gemini (Nano Banana Pro) redrew that corner, and only the
  corner was blended back in (`tools/temple-plans/retouch/`). The caption, the
  credits and the source sheet say so. David keeps the key in his own secret
  store; it is not in this repo.
- **Page 9, Kadesh replaced.** The Kadesh camp page (Homan's reading) was
  "a little weak." In its place: which Pharaoh, with every proposed date for
  Joseph and the Exodus, a timeline (`dates.svg`, from
  `tools/temple-plans/dates.py`) and the Merneptah Stele. The stele photo is a
  1904 public-domain placeholder; David hoped to photograph the stele himself
  on 28 November. Swap it in (`images/merneptah-stele-1904.jpg` →
  `photos/merneptah-stele.jpg`), fix the caption's "(photo 1904, public
  domain)", the credits line and the source sheet's picture tables.

Also from the album, for the Joseph sessions: item 0301 is the stela of the
vizier Samontu (GEM, label "01": Dynasty 12–13, granite, from Abydos; "shown
with his official seal hanging around his neck. His son Ankhu also later became
a vizier"), item 0302 its label. Compare Genesis 41:42.

## Podcasts (2026-12-03)

NotebookLM Deep Dives, made from the handout and the source sheet at commit
4b06821, in a fresh notebook ("Ancient Temples and Biblical Sanctuaries"):
short (Default preset) 15 min, "Israel's Temple and the Pagan Blueprint"; long
(Long preset) 33 min, "How Israel Inverted Ancient Temple Blueprints". Both
re-encoded to 64 kbps mono. The focus prompts asked for the ten parts in order,
the dates for Joseph and the Exodus laid out fairly with none chosen, and the
Coptic curtain at the end. The Merneptah photo swap (still pending) changes
only a picture and its caption, so it won't outdate them.

## Published (2026-12-05)

GroupMe post, Church Center resources (4: handout, short and long podcasts,
PDF, named "Bonus — …"), and a group email. The message said that David,
DeLisa and Makayla came down with the flu at the end of the trip, so the lesson
moved a week, to Sunday, December 13. The Merneptah photo was still the 1904
placeholder; swapping it later keeps every link the same.

## Possible later uses

- Joseph sessions (37–50): the Valley of the Kings tombs, the GEM's
  Tutankhamun galleries, the Nilometer at Philae (Pharaoh's dream of the Nile
  and the famine), Saqqara (the Djoser complex and the legend of Joseph's
  granaries), and the Talmud's "crypt of kings" for Joseph's coffin (*Sotah*
  13a).
- The Ben Ezra Synagogue is where the Cairo Geniza was found (Hebrew Ben Sira,
  the Damascus Document).
