# Teaching decisions (Aleksandr's feedback during the course)

These decisions used to live in the laptop's auto-memory. Cloud sessions can't see that, so they are here now, and they apply on the laptop and in the cloud. When Aleksandr gives new feedback of this kind in any session, add it here (date, decision, why, how to apply). Don't put it in auto-memory. If it contradicts CLAUDE.md, it is newer and wins; point out the conflict in the report.

## Lectures

- **Math first, then examples** (1 Dec 2026, L05). State the general definition, theorem and proof in symbols first, then the examples that apply it to a business case. Don't derive a definition out of a running example before stating it. When a proof needs a standard tool (integration by parts for the exponential mean and variance), teach the tool and do the proof directly. No clever detour, and no "we don't do this". *Why:* the raw math is easy to see on its own, and the example then shows the use. Pass this to chapter-writer and slide-designer for every new unit, and check that outlines follow "math block, then example".
- **Spell out the random variable** (24 Nov 2026). Before every distribution calculation in a lecture, write the step from story to model: "Let X = the number of …; each … is a success with probability …; independent; so X ~ Bin(n, p)". *Why:* these first-years struggle to turn "someone sells something" into X. Seminars may keep the recognition step as an exercise.

## Slides

- **Deck size after L04** (1 Dec 2026). L04's deck (53 slides + title) worked and the class finished a bit early, so decks may be about L04's size (50–55 slides) instead of the 30–40 in CLAUDE.md. Place the break by teaching weight, not mechanically after a section. It may come after the most important topic has started (L05: inside the normal distribution).
- **Decks stay in module 3** (27 Dec 2026). Every statistics lecture, from L08 on, gets a slide deck made from its chapter, as in module 2. This replaces the "skip lecture decks" line that was in `admin/statistics-delivery-plan.md`; the rest of that plan (whiteboard teaching, board plans in the lecturer copy) stands.

## Seminars

- **Technique first, then math/example pairs** (2 Dec 2026, S05). Open with drills on the technique the sheet needs (for S05: standard integrals and integration by parts). Then, for each topic, a plain-math problem (no story) followed by the same idea in a business example, then a starred tail. Cover the important distributions properly. No "find the mistake" item unless Aleksandr asks, whatever CLAUDE.md's "vary the framing" list says.

## Midterm and exams

- **Mock = midterm** (9 Dec 2026). Students were promised that the mock midterm (published with solutions) is practically the real one: the same problems, almost the same wording, new numbers, at most a small change in what a part asks. *Why:* a fair paper for business students who are not mathematicians. *How to apply:* write the mock first; each real variant is the mock with new numbers. Keep the difficulty at seminar level and check that new numbers don't make a variant harder (no awkward table lookups, no long arithmetic).
- **Problems come from seminars actually solved** (9 Dec 2026). Mock and exam problems are built on seminar problems that all three groups solved in class, listed in `admin/seminar-coverage.md`. Ask Aleksandr to update that list after each seminar.
- **Only very simple integrals** (9 Dec 2026). The class is weak at derivatives and integrals. A density like $f(x)=cx$ on an interval (find $c$, a probability, the mean) is the ceiling. No products of polynomials and exponentials, no integration by parts on a paper. *How to apply:* for continuous problems prefer the uniform, the exponential through its CDF formula, and the normal through the Φ table.
- **Exam problems in plain maths** (9 Dec 2026). Mock, midterm and exam problems are stated in plain mathematical terms ("$X\sim\operatorname{U}(-1,3)$", "events $A$ and $B$ with…", "an urn with 6 white and 4 black balls"), not as business stories. *Why:* easier for these students to read under time pressure. This overrides CLAUDE.md's "every concept arrives with a business situation" for assessment only; lectures and seminars keep their business cases.
- **No Python in mock or exam solutions** (9 Dec 2026). The solution is written the way a full-marks answer looks on paper.

## Build checks: accepted, don't report

- **Speaker notes** (`::: {.notes}`) in the published slide HTML are accepted (24 Nov 2026). They hold only timing and board cues. Not a leak, not a FAIL.
- **Solution figures** (13 Nov 2026). An image file produced inside a `::: sol` block, which the student HTML doesn't link, is accepted. Don't flag it or propose infra fixes. Solution *text* in the student HTML or PDF is still a leak.
