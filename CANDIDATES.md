# Candidates, 3x analysis, 3x file review

Bounty: u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8
"Corgi Astronaut Slurping Ramen in Zero Gravity", $2.05 over 5 places,
deadline 2026-12-23T16:45:00Z. Fee: FREE (kit fee show: no_entry_fee;
API entryFeeUsd=null).

Why + skill: a pairwise picture gag must read in under two seconds as one
iconic subject, so the brief was built as subject + action + style +
composition + technical layers with negative constraints (no text/logo/
watermark) and iterated one variable at a time — ai-image-prompting
(skills/ai-image-prompting/SKILL.md) — with concept-before-rendering,
3-5 thumbnails, focal point readable in <2s and a limited warm palette —
illustrator (skills/illustrator/SKILL.md). Both read in full and
security-checked: methodology only, no scripts run, no credentials.

## Concepts compared (all rendered and visually inspected)

- A. Hero slurp, red cup, tongue out, floating egg: funniest face, but one
  ear pokes through the helmet glass and the cabin edges are cluttered.
- B. Whole body floating before a huge Earth porthole, noodles escaping
  the cup: cleanest composition and clearest zero gravity, but the corgi
  is not actually eating — chopsticks hold nothing, no noodle reaches the
  mouth. Fails the core action of criterion 1.
- C. Bliss close-up, eyes squeezed shut slurping a noodle bundle lifted by
  chopsticks, corgi-print cup tethered, floating egg/noodles, Earth window:
  most charming, cleanest anatomy, but closed eyes give less connection
  and a steam wisp reads oddly in zero gravity.
- D. Edit of C, one variable changed (expression): eyes open and bright,
  looking at the viewer, joyful grin mid-slurp, tongue peeking, ears fully
  inside the helmet, steam removed. Winner: keeps C's clean scene and adds
  A's funny, viewer-connecting face.

## 3x analysis

1. Criteria/judge scoring: judge order is (1) depicting the full scene,
   (2) funniness of the weightless noodle struggle, (3) corgi charm,
   (4) visual craft, (5) inventiveness as one whole scene; dog, noodle cup
   and Earth must be findable at a glance. D shows every element large:
   corgi+helmet center-left, cup lower-right, Earth filling the window,
   chopsticks and the mouth-to-cup noodle bundle as the action line.
2. Winning pattern / differentiation: generic entries likely show a dog
   near a bowl; D's differentiators are the direct-to-viewer grin mid-slurp,
   the tethered corgi-print instant cup (instant ramen, not a bowl), and
   zero-gravity props orbiting the helmet (egg half, noodle squiggles,
   scallion rings) that sell weightlessness without clutter.
3. Build weaknesses: cabin props at the edges (photo, plant, star plush)
   add charm but risk clutter — kept because they stay at the frame edges
   and the focal triangle (face, cup, Earth) dominates; the cup's corgi
   print is a picture, not text, so no mangled-text risk; no watermark.

## 3x file review

1. Compliance vs criteria/rules: main.py at repo root writes one image to
   /output/entry.png; entry.jpg is 1024x1024 JPEG, 246,635 bytes (< 1 MiB
   gate); original picture; no text addressed to the judge; LICENSE is
   MIT (OSI-approved); README carries the three live make.fun badges.
2. Entry-file contents: main.py is hand-written, standard library only,
   deterministic (copies the shipped picture, validates JPEG magic and
   size, second editing pass added the whole-JPEG check); no network, no
   secrets, nothing read from outside the repository.
3. Package: README names the competition and links it, badges point at
   this competition and this repository; CANDIDATES.md records the
   concepts and this review; no extra files ship.

## v2 upgrade (2026-12-23, r1 175/1417, score 659053)

Why + skill: one-image pairwise judge reads at a glance; v2 must be one
iconic corgi+ramen zero-g subject, larger and clearer than v1, focal
point <2s — ai-image-prompting (5-layer prompt, negative constraints,
iterate one variable) + illustrator (concept before rendering, focal
point, limited palette) + eval-frameworks (rubric head-to-head sliced
by criterion, regression vs v1 baseline). All read in full,
security-checked: methodology only, no scripts, no credentials.
Fee re-verified FREE: kit `fee show` -> no_entry_fee; API fee=null.
Kit re-downloaded fresh; RULES.txt judge criteria in order:
(1) full scene, (2) funny weightless noodle struggle, (3) corgi charm,
(4) visual craft, (5) inventiveness as one whole scene; dog, cup and
Earth findable at a glance; clutter does not count.

### Concepts compared (all rendered + visually inspected)
- A. Noodle-ring struggle: corgi tilted, escaping cup top-right,
  chopsticks chasing it, one noodle bundle looping around the helmet
  like a Saturn ring into the slurping mouth, tongue out, eyes crossed
  up, egg/chashu/scallions orbiting, huge Earth window fills frame,
  zero cabin clutter. Winner.
- B. Extreme close-up face + giant foreground cup: charming and huge,
  but chopsticks hold nothing (noodle rises on its own) and small
  gibberish text-like marks on cup/patch. Dropped (known flaw).
- C. Sideways bliss, whole body, tethered red cup: clean, but raised
  chopsticks are empty and closed eyes lose viewer connection; too
  close to v1's composition. Dropped.

### Head-to-head v2-A vs v1 (rubric, sliced)
1. Full scene: tie — both show corgi, suit, window, Earth, cup,
   chopsticks, slurp. A larger in frame.
2. Funny struggle: A wins clearly — escaping cup + noodle ring +
   crossed eyes is a weightless wrestling gag; v1 is a calm slurp.
3. Charm: near tie — v1 face slightly cuter, A tongue/cross-eyes
   funnier; no decisive loss.
4. Craft: A wins — no cabin-edge clutter (photo/plant/plush gone),
   one window, one action line cup->ring->chopsticks->mouth.
5. Inventiveness: A wins — Saturn-ring noodle orbit is the take.
Verdict: submit A; expected decisive margin on criteria 2/4/5.

### 3x analysis (v2)
1. Criteria/judge: every element oversized; action line reads <2s.
2. Differentiation: generic entries = dog near bowl; A = noodle orbit
   gag, instantly distinguishable in pairwise thumbnail.
3. Weaknesses: tiny illegible mark on cup (not readable text, no
   watermark); helmet glass reflection near ear is clean; anatomy
   correct, ears inside helmet, two paws, chopsticks grip noodles.

### 3x file review (v2)
1. Compliance: main.py root writes /output/entry.png; entry.jpg
   1024x1024 JPEG 265,436 bytes (<1 MiB); original; MIT LICENSE;
   README 3 live badges.
2. Entry file: hand-written stdlib main.py; second pass adds JPEG
   SOF dimension check (1024x1024) on top of whole-JPEG + size checks;
   deterministic, no network/secrets.
3. Package: README updated to v2 scene; CANDIDATES records concepts,
   head-to-head, 3x+3x; no extra files ship.
