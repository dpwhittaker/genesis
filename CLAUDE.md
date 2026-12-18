# genesis — CLAUDE.md

This is the orientation doc for any agent (you) working in this project.
Human-facing details — project title, one-sentence summary, and tags — live
in `README.md`, which is what the landing page reads. Keep README current.

## Audience & tone

**Everything published on this site is read by the class participants** —
this is study material handed directly to them, not a private leader's guide.
So do **not** publish "leader notes" that talk *about* the participants or
that read as manipulative or patronizing (e.g. "expect them to feel
threatened," "frame it so they don't resist"). If a note would be awkward to
read aloud to the people it describes, it does not belong on the site.

Instead, write any such guidance **to the class directly, with empathy and
grace** — acknowledge honestly that some of this material can feel
unsettling, meet that feeling with respect, and invite the reader in rather
than managing them. Genuinely leader-only logistics (timing, what to skip)
can stay, but phrased as a warm note to everyone.

**Class time.** The group meets at **10am**. If any material refers to the
time of day, keep it generic — use **"today"**, never "tonight," "this
morning," or "this evening." The same handout may be read before, during, or
after the meeting, and on any day, so a fixed time of day will often be wrong.

## Sourcing quotations & translations

This is a **public** repo. Every quoted text (Scripture, ANE myths, rabbinic
or patristic sources) must rest on a translation we are licensed to publish.

**Always search for an existing, permissively licensed translation first —
only translate from scratch as a last resort.** Producing your own rendering
from the original language is a real option (we did it for the *Atrahasis*
Akkadian when the only modern translations were all-rights-reserved), but it
is slow and easy to get wrong. A vetted scholarly translation under an open
license is almost always the better choice. Look in this order:

1. **Public domain** — pre-1929 editions, ancient originals, JPS 1917 for the
   Tanakh, KJV/ASV/WEB, classic translations (King's *Enuma Elish*, Breasted,
   Charles Taylor / Singer for Pirkei Avot). No restriction beyond honesty.
2. **Permissive open licenses** — CC BY (e.g. Sefaria's *Mishnah Yomit* by
   Joshua Kulp). Free to use with attribution.
3. **"Copyleft" / restricted-but-open licenses** — CC BY-SA, **CC BY-NC-SA**
   (e.g. the eBL Akkadian corpus, ETCSL Sumerian texts). These are fine here:
   the site is **non-commercial** study material, so the NC clause is no
   obstacle, and we attribute and (for SA) share alike. Prefer these over a
   from-scratch translation.
4. **Translate it yourself** — only when 1–3 turn up nothing usable, or the
   only available translations are fully copyrighted. When you do, work from a
   public-domain or openly-licensed *original-language* edition, say plainly
   that it is "an original working translation," and cite the source edition.

Whatever the source, **record provenance and license on the text's own page**
(translator, edition, license, link) — see the `texts/` files in session 1
and 2 for the pattern. When in doubt about a license, surface it to the user
rather than guessing.

## Which readers to quote (from Session 13 on)

David's rubric for interpreters, given on 2026-11-03. It applies to handouts
and source sheets alike, from Session 13 forward:

- **Jewish writings: keep them if they are demonstrably first century AD or
  earlier,** including material that was demonstrably oral in the first century
  and written down later, **or if they are one of the classics compiled from
  older tradition: the Mishnah, the Talmud, or Targum Onkelos.**
  - In: the Hebrew Bible, the Septuagint, the Dead Sea Scrolls, *Jubilees*,
    *1 Enoch*, Ben Sira, Philo, Josephus, the other Second Temple writers, the
    Mishnah, the Talmud, and Targum Onkelos. Onkelos was added on 2026-11-03.
    The Talmud credits it to the Yavneh generation (*Megillah* 3a), calls it
    "our Targum" (*Kiddushin* 49a) and sets it for weekly reading (*Berakhot*
    8a–b). Flag its renderings like any other classic.
  - Out: everything else, unless that particular tradition is demonstrably
    first century or also appears in the Mishnah or Talmud. That covers
    *Genesis Rabbah* and the other midrash collections (*Tanhuma*, *Pirkei de
    Rabbi Eliezer*), the other Targums (Pseudo-Jonathan, Neofiti), and all the
    medieval commentators (Rashi, Ramban, Ibn Ezra, Radak, the Zohar…).
  - *Why:* some Jewish writing after the Temple fell in AD 70 takes on the
    flavour of a polemic against Jesus as Messiah. The Mishnah and Talmud hold
    some of this too, but they gather older traditions and are classics, so
    they stay. Onkelos is the same kind of book.
- **Red flag.** When the context of a kept Jewish passage holds anything that
  could hint at an argument against Jesus, flag it on the source sheet in red.
  - *Context* means the surrounding chapter or Talmud discussion, not just the
    lines quoted. Count a nearby passage as context unless there is a clean
    break in topic between it and the quoted lines. In the Talmud, a new
    mishnah counts as a clean break: *Sanhedrin* 10:3 and its discussion
    (109a, the men of Sodom) stay unflagged, although the discussion of the
    mishnah before it holds the Balaam and Jesus passages (106b, 107b). David
    decided this on 2026-12-17 ("the Balaam reference is quite subtle if it
    is about Jesus").
  - When the flag rests on a contested reading (for example, Balaam as a code
    for Jesus), the flag text says how far scholars actually go with it and how
    far the passage falls from the quoted lines. Session 13's flag on Avot 5:3
    is the pattern.
  - The parting of the ways was gradual, beginning at the top (the Temple
    leadership, the Sanhedrin, the sages) after AD 70, and decisive after Bar
    Kokhba (132–135). It was not a hard cutoff, so judge edge cases by date,
    sponsorship and content together. Session 13's NOTES.md weighs Targum
    Onkelos this way.
- **Christian writings of any date are allowed:** the fathers, the reformers
  and later writers. Give them their own flag, a different colour, when the
  quoted passage stands in the context of an argument against Jews or Jewish
  culture.
- **Flag markup** (the styles are in `assets/main.scss`):

  ```html
  <div class="flag flag-anti-jesus" markdown="1">
  **⚑ Flag: possible argument against Jesus.** What in the context, and where.
  </div>

  <div class="flag flag-anti-jewish" markdown="1">
  **⚑ Flag: Christian argument against Jews.** What in the context, and where.
  </div>
  ```
- **Handouts.** Calvin, Luther and other later Christian voices stay on the
  source sheets. They reach the handout only if they add something new about
  how the original hearers understood the text.
