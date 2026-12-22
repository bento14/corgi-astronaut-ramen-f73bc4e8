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
