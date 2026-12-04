# Teaching decisions (Aleksandr's feedback during the course)

These decisions used to live in the laptop's auto-memory. Cloud sessions can't see that, so they are here now, and they apply on the laptop and in the cloud. When Aleksandr gives new feedback of this kind in any session, add it here (date, decision, why, how to apply). Don't put it in auto-memory. If it contradicts CLAUDE.md, it is newer and wins; point out the conflict in the report.

## Lectures

- **Math first, then examples** (1 Dec 2026, L05). State the general definition, theorem and proof in symbols first, then the examples that apply it to a business case. Don't derive a definition out of a running example before stating it. When a proof needs a standard tool (integration by parts for the exponential mean and variance), teach the tool and do the proof directly. No clever detour, and no "we don't do this". *Why:* the raw math is easy to see on its own, and the example then shows the use. Pass this to chapter-writer and slide-designer for every new unit, and check that outlines follow "math block, then example".
- **Spell out the random variable** (24 Nov 2026). Before every distribution calculation in a lecture, write the step from story to model: "Let X = the number of …; each … is a success with probability …; independent; so X ~ Bin(n, p)". *Why:* these first-years struggle to turn "someone sells something" into X. Seminars may keep the recognition step as an exercise.

## Slides

- **Deck size after L04** (1 Dec 2026). L04's deck (53 slides + title) worked and the class finished a bit early, so decks may be about L04's size (50–55 slides) instead of the 30–40 in CLAUDE.md. Place the break by teaching weight, not mechanically after a section. It may come after the most important topic has started (L05: inside the normal distribution).

## Seminars

- **Technique first, then math/example pairs** (2 Dec 2026, S05). Open with drills on the technique the sheet needs (for S05: standard integrals and integration by parts). Then, for each topic, a plain-math problem (no story) followed by the same idea in a business example, then a starred tail. Cover the important distributions properly. No "find the mistake" item unless Aleksandr asks, whatever CLAUDE.md's "vary the framing" list says.

## Build checks: accepted, don't report

- **Speaker notes** (`::: {.notes}`) in the published slide HTML are accepted (24 Nov 2026). They hold only timing and board cues. Not a leak, not a FAIL.
- **Solution figures** (13 Nov 2026). An image file produced inside a `::: sol` block, which the student HTML doesn't link, is accepted. Don't flag it or propose infra fixes. Solution *text* in the student HTML or PDF is still a leak.
