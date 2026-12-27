# Statistics at the whiteboard

Module 3 only, January–March 2027. Follow the eight topics in the [course plan](course-plan.md). The timetable is pending. Leave probability materials and delivery unchanged.

This plan covers lectures only. All existing seminar arrangements, materials, teaching conventions and grading remain in force.

## What should students be able to do a year later?

Imagine a manager says, “Late deliveries fell from 8% to 6% after we changed carriers. Should we switch all routes?” A first-year International Business student should be able to check the claim, do the basic arithmetic and explain what remains uncertain. Use that standard to decide what deserves time at the board.

| Skill from the full course | What a student can say or do |
|---|---|
| Read data critically | Identify the observation, units, population, sample and denominator. Ask how missing records or a biased sample might distort the answer. |
| Reason about risk | Distinguish the share of orders that arrived late among express orders from the share of express orders among late orders. Use expected cost to compare options and explain why a costly rare outcome still matters. |
| Describe a distribution | Read a table or sketch a graph. Choose a mean, median or percentile for the question. Describe spread and investigate unusual observations. |
| Judge an estimate | Distinguish variation among customers from uncertainty about an average. Interpret a confidence interval in context and explain what a larger sample can and cannot fix. |
| Compare groups fairly | Choose a method for counts, proportions or measurements. Check whether observations are paired or independent. Report the size and direction of a difference and consider whether it matters. |
| Use a relationship responsibly | Interpret a correlation and a regression slope, make a prediction within the observed range and explain why association alone cannot establish cause. |
| Communicate a decision | Give a numerical finding with units, describe one limitation and name the information that would change the recommendation. |

Probability supplies the reasoning about risk and repeated samples. In statistics, recall a familiar result just before using it. For example, revisit the spread of a sample mean when building intervals. Keep the existing probability lectures intact.

## How much mathematics to teach

Students should be able to set up a familiar problem, carry out a short calculation by hand, judge whether the answer is plausible and explain it in ordinary English. Spend time on why the method fits and where its inputs come from. When a calculation repeats, work one term fully and let the class predict the next.

Keep the full [programme outcomes](course-info.md), including derivations of the sampling distributions for the mean, proportion and variance. Work through the key steps with the class. Pause to ask which assumption made a step possible or why a quantity changes. Keep the full reasoning in the chapter for revision. A student who can repeat a derivation should also be able to explain what it tells us about a new sample.

Students reported losing the explanation while copying numbers and listening in English. When the lecturer wrote by hand, they could follow. Use the whiteboard and ordinary notebooks for the whole lecture. Every essential question, formula, drawing and conclusion goes on the board. Nobody needs a device, handout, outside reading or software.

## Make the first unit in this order

1. **Lecturer’s board plan.** For L08, Data and samples, sketch each board as students should see it before erasing. Put these sketches in the private lecturer copy. Include the exact lines to write, a short spoken explanation, the question to ask, the expected answer and what stays on the board. Mark one example to omit if time runs short. Rehearse the writing once.
2. **Course chapter for revision.** Turn the same sequence into the existing Quarto chapter. Use the same headings, symbols, examples and conclusions as the notebook. Include fuller reasoning for students who missed a step. Keep timing, prompts to the lecturer and unreleased answers private. Students can use the chapter after class.
3. **Questions for the lecture.** Add one short prediction and one change to the example in the lecturer copy. Prepare an expected explanation in a single sentence. Use these orally during the lecture.

Pilot these three items before preparing later units. Skip separate worksheets and software demonstrations. Each statistics lecture still gets a slide deck, made from the finished chapter with `/slides LNN` as in module 2 (decided 27 Dec 2026). The lecture itself is taught at the whiteboard, so nothing essential may appear only on a slide.

## How to teach one board

Reserve the left edge for the question, given numbers and units. Use the centre for the formula and working. Keep the right edge for the conclusion. On a small board, keep the givens in the top row and write the conclusion under the working.

1. **Listen.** Give the question in one sentence. Explain a new term in simple English. Say each symbol aloud, for example “x-bar, the sample mean”. Give students time to read.
2. **Write together.** Write the general formula, then the substitution, then the answer with units. Pause after each line. While students copy, say only what is being written.
3. **Explain.** Wait for pens to stop. Point to one number and ask where it came from. Accept a number or a few words first. Model a short English sentence and write it down.
4. **Change one thing.** Ask for a prediction before any more calculation. Give everyone a few seconds to decide. Ask for the reason, then let students finish copying before erasing.

A useful opening promise is “I’ll write down everything you need in your notes. When I ask you to listen, you can put your pen down.”

## L08 pilot, about 15 minutes within the lecture

After defining a sample and introducing mean and median, draw this board in stages. Keep the original data visible. The final row is a prediction question, so wait before filling in the answers.

| Time | What goes on the board | What to ask while pens are down |
|---|---|---|
| 0–3 min | Five waiting times in minutes, ordered from shortest to longest. 2, 3, 4, 5, 6. | Which observation is in the middle? |
| 3–7 min | Mean = sum of observations / number of observations. Write x̄ = (2 + 3 + 4 + 5 + 6) / 5 = 4 min. Median = third value = 4 min. | We got 4 twice. Did we use the same rule? |
| 7–11 min | Change only 6 to 36. Write the new sample below the first. | Which answer will move? Can you tell without adding? |
| 11–15 min | New mean = 50 / 5 = 10 min. Median = 4 min. Write “One long wait raised the mean. The middle wait stayed the same.” | Why did the mean rise by 6 minutes when one wait rose by 30? |

Before erasing the board, ask which number to use to recover total waiting time for the five customers. The mean times five gives 50 minutes. Then ask which number describes the middle customer. This prevents a blanket rule such as “always use the median if there is a long wait”.

## What to write and what to vary across the module

| Topic | Work together by hand | Change one thing and ask for a reason |
|---|---|---|
| Data and samples | Use the same ordered sample for centre, spread, a step of the empirical CDF and simple plots. Explain what dividing by n or n − 1 estimates. | Change the largest value. Which summaries move? |
| Sampling distributions | Draw several small samples and their means. Show how averaging independent observations leads to σ/√n. | Quadruple n. Why does the standard error halve? |
| Point estimation | Work a short method of moments example and a likelihood example. Label the unknown parameter and the observed data. | Take a new sample from the same population. Which quantity stays fixed? |
| Confidence intervals | Build an interval from estimate, critical value and standard error. | Hold the sample fixed and increase confidence. Which way do the endpoints move? |
| Hypothesis testing | State the claim and assumptions. Connect the observed difference to its standard error, a test statistic and a p-value. Explain both possible decision errors. | If the same estimated saving comes from a much smaller sample with similar spread, how does the strength of evidence change? |
| Two samples | Draw two columns of before-and-after values. Compute differences within pairs. | Suppose the second column comes from different people. Can we still subtract row by row? |
| Chi-square tests | Draw a small table and calculate an expected count and its contribution to the statistic. | Keep the expected count fixed and double the gap. What happens to that contribution? |
| Correlation and regression | Sketch a scatterplot and line. Work a slope, prediction and residual with units. | Express sales in thousands of roubles instead of roubles. What happens to the slope and the prediction in roubles? |

These are teaching examples. Keep all methods in the syllabus. If the first two topics share a lecture day, shorten repeated arithmetic in the lecture and protect the explanation of sample spread versus standard error.

## Return to the delivery decision as the course progresses

Use the carrier example three times, each time writing the complete figures again. Give students a moment to think before asking for a sentence in English.

1. **When describing data**, write “Old carrier, 8 late orders out of 100. New carrier, 6 out of 100.” The observed late rate fell by 2 percentage points, a 25% relative reduction. Ask why both headlines describe the same change.
2. **When comparing proportions**, replace the counts with 800 out of 10,000 and 600 out of 10,000. The estimated difference stays the same. With independent orders and comparable sampling, the standard error is one tenth as large. Ask which comparison gives a more precise estimate and why.
3. **When discussing relationships**, reveal that the new carrier served mainly short routes. Ask what comparing the two overall rates leaves out. More orders alone cannot resolve the difference in route mix. Compare carriers on similar routes and consider a randomised trial where feasible.

Finish with a recommendation students could write in a short email. “We observed two fewer late deliveries per 100 orders with the new carrier. Its routes were shorter, so we cannot tell how much of the difference the carrier caused. Compare similar routes and check the extra cost per delivery before switching.”

## Review the first two lectures

At the end of L08 ask “Which line did you miss while writing?” and “Why did the mean change?” In the next lecture, change the numbers and ask for a prediction before calculating. Listen separately for the choice of method, arithmetic and explanation.

If students miss lines, slow the transitions and erase less often. If they calculate correctly but struggle to predict, replace a repeated calculation with a comparison. If they can point to the answer but struggle to phrase it, offer a sentence starter such as “The median wait stayed the same because …”. Adjust the remaining lectures using these observations.
