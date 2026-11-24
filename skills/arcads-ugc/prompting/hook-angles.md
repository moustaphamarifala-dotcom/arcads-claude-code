# UGC hook archetypes

**Use when:** Phase 3 of the `arcads-ugc` skill — choosing which angles to test. Craft (camera
physics, person, setting, imperfections) is in
[seedance-2-ugc.md](../../arcads-external-api/prompting/prompt-library/seedance-2-ugc.md); this file
is only about the first three seconds.

**How to use it:** Take the buyer's objection from the brief. Find the archetypes that answer *that*
objection. Draft one hook per archetype. Never test two hooks from the same archetype — you would
learn nothing from the comparison.

A hook is not a topic. It is a **reason to not scroll**, delivered before the viewer decides.

---

## The 10 archetypes

### 1. Price objection
**Answers:** "it's too expensive" / "the cheap one is the same"
**Pattern:** name the price gap, then withhold the reason.
> "This one costs three times less. Guess why."
> "I paid 40 for this. The one next to it was 12. Watch."

Works because it promises a verdict the viewer can use. The withheld reason is what keeps them to
the end. **Never resolve it in the hook.**

### 2. Myth break
**Answers:** "they're all the same" / a belief the category repeats
**Pattern:** state the common belief, then refuse it flatly.
> "Everyone says they're all the same quality. They're not."
> "You were sold an imitation. Here's how to tell."

Needs a real demonstration behind it. A myth break with nothing to show reads as a sales pitch and
loses the second half of the video.

### 3. Demonstration (silent)
**Answers:** "I don't believe the claim"
**Pattern:** no dialogue at all. One sound, one gesture, on-screen text.
> *(the sound of the material alone, text on screen: "Turn the sound on")*

The strongest archetype for anything tactile — fabric, food, packaging, mechanism. It also sidesteps
the weakest part of generated video (speech), which is why it often outperforms talking heads.
Set `audioEnabled: true` and put the instruction in on-screen text, not dialogue.

### 4. Mistake warning
**Answers:** "I don't know how to choose"
**Pattern:** name the error the viewer is probably about to make.
> "For a wedding, don't buy this one."
> "If it does this when you fold it, put it back."

Self-interest beats curiosity. The viewer stays because the information protects them from loss.

### 5. Overheard objection
**Answers:** whatever the comments actually say
**Pattern:** open on a screenshot of a real comment, then answer it.
> *(comment on screen, then)* "Alright. Answer."
> "Someone told me this is overpriced. Let me show you the inside."

Only use a **real** comment. It brings its own credibility, and fabricating one wastes the single
advantage of the format.

### 6. Before / after
**Answers:** "will it work for me"
**Pattern:** show the end state first, then rewind.
> "This is the same piece. Three washes apart."
> "Left: a month ago. Right: today. Same product."

Lead with the result. A chronological before/after gives the payoff to viewers who already left.

### 7. Behind the scenes
**Answers:** "who am I actually buying from"
**Pattern:** let them into a process they have never seen.
> "New shipment. Opening it now."
> "This is what 40 pieces look like before they get sorted."

Builds the trust that converts later; rarely the best performer on views alone. Pair it with a
scarcity line **only when true** — a false "6 left" is found out and costs more than it earns.

### 8. Comparison in frame
**Answers:** "how do I tell them apart"
**Pattern:** two options side by side, the difference made visible.
> "Same price. One of these lasts a year."
> "Three qualities, three occasions. Which is yours?"

The clearest archetype for anything with grades or tiers. Requires both items physically in frame —
describing a comparison is not one.

### 9. Direct question
**Answers:** low involvement — the viewer has no objection yet
**Pattern:** a question only the target can answer, in their words.
> "Do you know what you're actually paying for?"
> "Quick — which of these two is the real one?"

The weakest archetype on its own and the easiest to write badly. It works as a **control** in a
test: if a real angle can't beat the plain question, the angle isn't the problem.

### 10. Confession
**Answers:** "this feels like an ad"
**Pattern:** admit something against your own interest, then redirect.
> "I'm not going to pretend this is cheap."
> "I got this wrong for two years. Here's what changed."

Disarms the ad filter. It is also the archetype most often faked, so the confession must cost you
something real or it inverts and reads as a technique.

---

## Choosing which to test

| Objection in the brief | Try these three |
|------------------------|-----------------|
| Too expensive | Price objection · Comparison in frame · Confession |
| They're all the same | Myth break · Demonstration · Comparison in frame |
| I don't believe it | Demonstration · Before / after · Overheard objection |
| I don't know how to choose | Mistake warning · Comparison in frame · Direct question |
| Who are you | Behind the scenes · Confession · Overheard objection |
| No objection yet | Direct question · Demonstration · Mistake warning |

## Rules

- **One variable.** The hook changes; the body script, the speaker, the setting, and the duration do
  not. Otherwise the test has no result.
- **Three seconds.** Say the hook out loud. Over three seconds, cut words.
- **No invented proof.** No fabricated price, review, customer, shipping country, or stock count.
  If the claim isn't true, pick a different archetype.
- **Silent beats count as hooks.** Archetype 3 regularly beats every talking variant. Test it even
  when the user expects someone to speak.
