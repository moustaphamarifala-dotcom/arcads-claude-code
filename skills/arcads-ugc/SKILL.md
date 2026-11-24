---
name: arcads-ugc
description: >-
  End-to-end pipeline for UGC video ads through Arcads — brief in, a tested set of selfie-style
  creator videos out. Handles brief intake, hook angles, script writing, the dialogue gate, route
  selection (talking-head Seedance 2.0, product-in-hand two-step, recurring AI ambassador,
  lip-synced avatar script), credit estimation, generation, polling, and a variant test table.
  Use when the user asks for UGC ads, creator-style videos, testimonials, product reviews,
  unboxings, talking-head ads, TikTok/Reels ads, "make me ads with an AI actor", or wants several
  hook variations of the same ad to test.
---

# Arcads UGC — brief to tested ad set

This skill is the **front door** for UGC video work. It decides the route, writes the scripts, and
drives the Arcads API end to end. It does **not** restate prompt craft — that lives in the
`arcads-external-api` prompt library, and this skill tells you exactly which file to read at each
step.

**Load `../arcads-external-api/SKILL.md` alongside this one.** That skill owns auth, endpoints,
polling, logging, the session folder, image QA, and the cost gate. This skill owns the creative
workflow and the testing discipline on top of it.

## Hard rules (never bend these)

1. **No free route exists for video.** Arcads video generation costs credits. If the user has no
   key or no credits, say so plainly. The Gemini fallback
   (`scripts/generate-image-ad-gemini.py`) covers **image** creatives only — never offer it as a
   video substitute.
2. **Every credit total is an estimate.** Arcads exposes no billing endpoint. Label totals as
   estimates and tell the user to confirm exact pricing in the Arcads platform. Never invent a
   number: read `logs/arcads-api.jsonl` first, then `MASTER_CONTEXT.md`, then ask.
3. **Log every generation call** to `logs/arcads-api.jsonl` — config and IDs only. Never log prompt
   text, API keys, or Authorization headers.
4. **The dialogue gate is non-negotiable.** No video with speech is generated before the user
   approves the numbered dialogue block. Approval of the angle, the cost, or the template is not
   approval of the dialogue.
5. **Never generate before the cost confirmation.** Both gates — dialogue and cost — must pass.

## Phase 0 — Preflight

1. Run `./scripts/check-arcads-env.sh`. On failure, follow the setup flow in
   `../arcads-external-api/SKILL.md` (editor-first: the key goes in `.env`, not in chat).
2. Read `MASTER_CONTEXT.md` — brand voice, default product, credit rates, past learnings. If the
   credit-rate table is empty, note it now; you will need it at Phase 4.
3. Create or reuse today's dated folder and project (`Arcads API - YYYY-MM-DD`) per
   `../arcads-external-api/SKILL.md` → *Session setup*. Hold the `projectId` for the session.
4. Glance at `references/products/` and `references/influencers/` — an existing asset may remove a
   whole generation step.

## Phase 1 — Brief intake

Ask these in **one** message, with your best guess pre-filled from `MASTER_CONTEXT.md` so the user
can answer by correcting rather than composing. Do not ask one at a time.

| # | Question | Why it changes the output |
|---|----------|---------------------------|
| 1 | **Product** — what exactly is being sold | Anchors every layer of the prompt |
| 2 | **One real benefit** the buyer gets | The script's payload; vague benefit = vague ad |
| 3 | **The objection** that stops them buying | Decides which hook archetype wins |
| 4 | **Who speaks** — age, gender, look, accent | Layer 2 of the prompt formula |
| 5 | **Where** — the room, the clutter | Layer 3; generic settings read as AI |
| 6 | **Language** of the dialogue | Affects word count → duration |
| 7 | **How many hook variations** to test (default 3) | Drives the cost estimate |
| 8 | **Do you have a photo** of the real product | Decides Route A vs Route B below |

If the user answers thinly ("just make me an ad"), do not stall: pick defaults from
`MASTER_CONTEXT.md`, state the assumptions in one short block, and carry on. A concrete draft they
can correct beats a questionnaire.

## Phase 2 — Route selection

Pick **one** route. Shortest path wins — do not build a character sheet or a script/actor flow
unless the route calls for it.

| Route | Choose it when | API path | Read first (MANDATORY) |
|-------|----------------|----------|------------------------|
| **A. Talking-head UGC** *(default)* | One person talks to camera, 4–15 s, the product can be generated rather than matched | `POST /v2/videos/generate`, `model: "seedance-2.0"`, `aspectRatio: "9:16"`, `resolution: "720p"` | [seedance-2.md](../arcads-external-api/prompting/prompt-library/seedance-2.md) → [seedance-2-ugc.md](../arcads-external-api/prompting/prompt-library/seedance-2-ugc.md) |
| **B. Product-in-hand** | The real product must look **exactly** right (packaging, logo, fabric) and the user has a photo | **Two-step:** `POST /v2/images/generate` (`nano-banana-2`, `refImageAsBase64`) → **user approves the still** → that still as `startFrame` on `POST /v2/videos/generate` | [product-showcase.md](../arcads-external-api/prompting/prompt-library/product-showcase.md) → [seedance-2-ugc.md](../arcads-external-api/prompting/prompt-library/seedance-2-ugc.md) |
| **C. Recurring ambassador** | The same face must appear across many future ads | Character sheet first (two-pass), save to `references/influencers/<name>/`, then run Route A or B with the hero as reference | [character-sheet.md](../arcads-external-api/prompting/prompt-library/character-sheet.md) (or [character-sheet-gpt-image-2.md](../arcads-external-api/prompting/prompt-library/character-sheet-gpt-image-2.md) for a stylized look) |
| **D. Lip-synced script** | The words must be spoken **verbatim** — claims, legal copy, a precise offer | `POST /v1/scripts` → `POST /v1/scripts/{id}/generate` (real actors + voices) | `../arcads-external-api/prompting/guide.md` |

**Routes A–C generate speech from the prompt text**, so the delivery is an interpretation of your
script, not a recitation. When exact wording matters, that is Route D — say so rather than
promising word-perfect output from Seedance.

Using Veo 3.1, Sora 2 or Kling 3.0 instead? Read [ugc-selfie-style.md](../arcads-external-api/prompting/prompt-library/ugc-selfie-style.md) for the cross-model
formulas and per-model negative prompts, and respect each model's duration limits from
`../arcads-external-api/SKILL.md` → *Script length → video duration*.

## Phase 3 — Hooks, then script

The first three seconds decide whether the rest of the ad is ever seen, so the hook is the variable
worth testing — not the body.

1. Read **[prompting/hook-angles.md](prompting/hook-angles.md)** and pick the archetypes that fit
   the objection from Phase 1, question 3.
2. Draft **N hooks** (N = the user's variation count), each a genuinely different *angle* — not a
   reworded version of the same sentence. Two hooks that make the same promise teach you nothing.
3. Write **one** body script, shared by every variation. That is what makes it a test: one variable
   changes, everything else is held constant.
4. Count words. At ~2.5 words/second, set `duration` per the table in
   `../arcads-external-api/SKILL.md`. Include at least one **silent action beat** per video —
   sipping, inspecting, reacting. A face talking nonstop for 15 seconds reads as AI.
5. Run the **dialogue gate** in the exact format given in `../arcads-external-api/SKILL.md` →
   *MANDATORY dialogue confirmation gate*: numbered lines, beat labels, silent beats marked, word
   count, fit verdict, then `Approve this dialogue? (yes / edit / rewrite)`.

Present the hooks as a numbered list with the archetype named, so the user learns which angle wins
and not merely which video performed:

```
Hook variations to test (same body script in all three)

  1. [PRICE OBJECTION]  "This costs three times less. Guess why."
  2. [MYTH BREAK]       "You were sold an imitation. Here's how to tell."
  3. [DEMONSTRATION]    (no words — the sound of the fabric, text on screen: "Turn the sound on")
```

## Phase 4 — Credit estimate

Follow `../arcads-external-api/SKILL.md` → *Credit cost estimation*. Source order is
`logs/arcads-api.jsonl` → `MASTER_CONTEXT.md` → ask the user, and cite which one you used. Route B
and Route C cost **more than the video line implies** — the image steps and any QA retries are
billed too, so put them on their own rows:

```
Estimated credit cost — 3 hook variations, Route B
  Nano Banana 2 still (product in hand) × 1 = ~X credits   (source: ...)
  Seedance 2.0 15s i2v                   × 3 = ~Y credits   (source: ...)
  ─────────────────────────────────────────────
  Estimated total: ~Z credits

⚠️ Estimate only — confirm exact pricing in the Arcads platform.
Proceed? (yes/no)
```

Wait for `yes`. If no source has data for this configuration, ask the user for the rate and write
their answer into `MASTER_CONTEXT.md` so the next session does not have to ask.

## Phase 5 — Generate

1. Fire **N separate calls** with identical payloads except the hook text — the API has no batch
   parameter. Parallel where possible.
2. Include `projectId` wherever the DTO accepts it.
3. **Immediately after each POST succeeds**, append the log entry to `logs/arcads-api.jsonl`
   (model, duration, resolution, aspectRatio, audioEnabled, reference counts, promptWordCount,
   assetId, plus `hookArchetype` so the log can later be joined to performance).
4. Mind the Seedance 2.0 constraint: `referenceVideos` and `referenceImages` **cannot be combined**
   in one request. See `../arcads-external-api/reference.md`.

## Phase 6 — Poll, QA, file

1. Poll `GET /v1/videos/{videoId}` / `GET /v1/assets/{id}` concurrently until `generated` or
   `failed`. Update each log entry with `status`, `creditsCharged`, `generationTimeSec`,
   `videoUrl`, `thumbnailUrl`, `error`.
2. **Route B and C:** run the image QA loop from `../arcads-external-api/SKILL.md` on every still
   before it becomes a start frame — hands, fingers, duplicated features, garbled product text. A
   defective still produces a defective video and bills you twice.
3. Assign **every** asset to the session `projectId` — including failed attempts and intermediate
   stills — via `POST /v1/assets/add-to-project`.
4. Save to `outputs/ugc/<YYYY-MM-DD>-<slug>/` and open the folder (`xdg-open` on Linux, `open` on
   macOS, `explorer` on Windows).

## Phase 7 — Deliver and set up the test

Return a numbered list of watch URLs matched to their hook archetype, then hand over a test table.
Without it the user has three videos and no way to learn from them.

```
| # | Hook archetype | Video | Posted | Views | Saves/Shares | Messages | Verdict |
|---|----------------|-------|--------|-------|--------------|----------|---------|
| 1 | Price objection | <url> |        |       |              |          |         |
| 2 | Myth break      | <url> |        |       |              |          |         |
| 3 | Demonstration   | <url> |        |       |              |          |         |
```

Set the winning threshold **before** anything is posted: a winner is an ad that beats the median of
the account's recent posts by 3×. Anything less is noise at low volume. When a winner appears,
exploit it — regenerate it as 5 variations changing only one element at a time (first frame,
setting, speaker, pacing, call to action) and keep the hook that won.

Close the session by appending a dated note to `MASTER_CONTEXT.md` under Changelog: which archetype
was tested, which route, total credits actually charged.

## Supporting files

- [prompting/hook-angles.md](prompting/hook-angles.md) — 10 UGC hook archetypes with dialogue
  patterns and the objection each one answers.
- `../arcads-external-api/SKILL.md` — auth, endpoints, cost gate, dialogue gate, logging, QA.
- `../arcads-external-api/prompting/prompt-library/seedance-2-ugc.md` — the 9-layer prompt formula.
- `../arcads-external-api/prompting/prompt-library/ugc-selfie-style.md` — cross-model UGC craft.
- `../arcads-external-api/prompting/prompt-library/product-showcase.md` — product-in-hand two-step.
- `../arcads-external-api/prompting/prompt-library/character-sheet.md` — recurring ambassador.
- `../arcads-external-api/prompting/clone-ad/SKILL.md` — when the user hands you a competitor ad to
  rebuild rather than a brief.
