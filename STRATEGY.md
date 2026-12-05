# Strategy — Draw the Cutest Puppy

Competition: `u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8`
Entry: a golden retriever puppy sitting in a soft garden, drawn entirely in code
(`generate.py`, PIL only — no photos, no network, no downloaded assets).

## 1. Why a golden retriever puppy

The brief asks for the *cutest* puppy, so the breed choice is the first strategic
decision, not a default. A golden retriever puppy wins on three counts:

- **Instant recognition.** Almost everyone has a mental image of a golden
  retriever puppy — floppy ears, cream muzzle, golden coat. The viewer spends
  zero seconds figuring out *what* they are looking at, and all their attention
  goes to *how cute* it is.
- **Built-in warmth.** The golden coat (RGB 232, 178, 92) is a warm, sunny color
  that reads as friendly before any detail registers. A grey or black puppy
  would need more work to feel soft; gold does half the job for free.
- **No uncanny-valley risk.** A stylized drawing of a golden puppy is charming
  by default. A realistic breed with sharper features (husky, shepherd) drawn
  in flat shapes would look stern or wrong. Goldens forgive simplification —
  round shapes suit them.

## 2. Cuteness, engineered in layers

Cuteness here is not one feature; it is a stack, so that if a judge only
notices two of them, the picture still works.

**Layer 1 — the face (the whole picture is the face).** The head is a 410 px
wide circle on a 1024 px canvas — roughly 40% of the image width. Everything
else is scenery. Inside the face:

- **Big round eyes, 84 px across**, with a white rim, brown iris, black
  pupil, and *two* white sparkle highlights per eye, plus three short lashes
  and a raised happy-eyebrow arc above each. The double sparkle is the
  single most important detail: it makes the eyes look wet, alive, and
  looking *at* the viewer.
- **Long floppy ears** hanging down both sides of the head (ellipses from
  y=260 to y=560), darker gold than the coat, with little fur tufts at the
  tips. Floppy ears read as "puppy" more than any other single trait —
  adult dogs' ears stand up; puppies' droop.
- **Cream muzzle and pink blush cheeks**, a shiny black nose with a white
  gloss highlight, and a small pink tongue sticking out below the mouth.
  The tongue is the "smile": without it the face would be cute but neutral;
  with it, the puppy is *happy*.
- **A forehead tuft** — two small overlapping triangles of lighter gold —
  which breaks the perfect circle of the head and makes it look like fur
  instead of a ball.

**Layer 2 — the body language.** The puppy sits upright, front legs straight
with tiny toe lines, hind paws peeking out at the sides, and a thick curved
tail on the right with two white motion arcs beside it. A sitting puppy with
a wagging tail is a puppy that wants to play — the pose tells a tiny story
("come play with me") instead of just presenting a portrait.

**Layer 3 — the props.** A red collar (214, 48, 49) with a golden bell is the
only saturated accent on the puppy itself. It does three jobs: it gives the
puppy an owner (this is *someone's* beloved pet, not a stray), it anchors
the bottom of the face with a horizontal band of contrast, and the bell is a
small joke — a puppy so small it wears a bell like a kitten.

**Layer 4 — the garden.** The puppy does not float on white. A soft sky
gradient (pale blue, 178, 226, 255 → 224, 245, 255) meets a grass gradient
at y=700; a glowing sun sits top-left; three fluffy white clouds drift
across the sky; eight small flowers (pink, white, purple petals, yellow
centers) dot the grass; and a pink butterfly with white wing spots hovers
top-right at (845, 430), roughly at the puppy's eye level — as if the
puppy is watching it. The butterfly is the second character in the scene:
it gives the puppy something to look at, which is why the puppy's gaze
feels directed instead of blank.

## 3. Composition

- **Centered, symmetric, low horizon.** The puppy is dead center (x=512),
  the sky takes the top two-thirds, the grass the bottom third. Symmetry
  suits a face-first portrait: the eyes sit on either side of the center
  line, so the viewer locks onto the face immediately.
- **Soft ground shadow.** A flat green ellipse under the body (300, 820 →
  724, 865) grounds the puppy — without it, a flat-color drawing looks
  like a sticker floating on the page.
- **Deliberate overlap.** The body was shifted up 120 px so its top
  (y=580) overlaps the head's bottom (y=595). That overlap closes the
  "sky gap" between head and body that would otherwise split the puppy in
  two. The head and body read as one connected animal.
- **Color discipline.** The whole picture uses one warm family (gold,
  cream, brown, pink, red) against one cool family (sky blue, grass green).
  The warm puppy pops off the cool background without any outline-heavy
  cartooning; the only strong contrast inside the puppy is the black nose
  and pupils, which is exactly where the eye should land.

## 4. Technical approach — drawing with PIL primitives

The image is generated by `generate.py` using only Pillow primitives:
ellipses, arcs, lines, polygons, and rounded rectangles, plus a small
`fur_strokes` helper that draws 56 short strokes radiating around the head
and 40 around the body so the silhouette reads as fluffy fur rather than a
smooth balloon. Gradients are built row by row with a `lerp` helper
(sky and grass), which is the cheapest way to get a soft, non-flat
background without any image assets.

Why code-drawn instead of a photo or an AI image:

- **Determinism.** The same script always produces the same pixels. There
  is no lottery over a generator's output, no artifact to fix, no
  licensing question — every pixel is ours.
- **Control.** Every cute feature is a number I chose: eye diameter 84 px,
  ear length 300 px, tongue 60 px tall. If a feature is wrong, I change a
  number, not a prompt.
- **Clean pipeline.** `main.ts` (Node, standard library only) just copies
  the generated `entry.png` into `MAKEFUN_OUTPUT_DIR` — no PIL in the
  entrypoint, so the grader environment cannot fail on a missing image
  library. The output is 1024×1024 and saved with `optimize=True`, well
  under the 1 MiB limit.

## 5. How this meets the brief

- **Cuteness first.** The face occupies ~40% of the frame; the eyes,
  tongue, and floppy ears are the largest, brightest, and most detailed
  elements. A judge sees "cute puppy" in the first half-second.
- **Charm second.** The wagging tail, the bell, the butterfly, and the
  flowers turn a portrait into a moment — a puppy in its garden, mid-play.
  Charm is what keeps the judge looking after the first half-second.
- **Image quality.** 1024×1024, clean flat-color shapes with soft gradients,
  no compression artifacts, no stray pixels, no text, no watermark. The
  image is simple on purpose: at thumbnail size (how judges first see it)
  the face still reads clearly, because the composition is one big round
  head on a calm background.
- **Originality.** This is not a photo of a real puppy and not a generic
  AI render. It is a drawing built shape by shape in code, with a specific
  scene (garden, butterfly, bell) that no stock image has. The originality
  is in the construction: the same script, run anywhere, draws *this*
  puppy and no other.

## 6. What I deliberately left out

- **No text or caption.** Words would compete with the face and would
  date the image; the puppy should work in any language.
- **No second puppy.** Two puppies split attention and halve the face size.
  One puppy, one face, one emotional target.
- **No sunglasses, hats, or costumes.** Accessories are the generic way to
  make an animal picture "funny"; they would hide the ears and forehead
  tuft, which are the actual cuteness. The only accessory is the collar,
  because a collar belongs to a real pet.
- **No attempt at photorealism.** PIL primitives cannot fake fur
  convincingly, and a half-realistic puppy would look wrong. The flat,
  storybook style is honest about what it is — and it is the style where
  big eyes and a pink tongue look intentional instead of broken.
