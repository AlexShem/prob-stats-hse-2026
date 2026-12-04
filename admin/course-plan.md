# Course plan (draft for review)

Classic sequence: probability in module 2, statistics in module 3. There is no programming or tools layer: Python only appears as a check at the end of seminar solutions.
Session numbers follow `admin/schedule.md`. Lecture N = one lecture day (usually two 80-minute slots). Seminar N is the same sheet for G1, G2 and G3.
"Ref." points to the colleague's course (`sources/Модули_1_2_новые.summary.md`, line numbers in the source file). A dash means we write it from scratch.

## Module 2: probability (Nov–Dec 2026)

| Lecture | Date | Topic | Ref. |
|---|---|---|---|
| L1 | Sat 7 Nov (2 slots) | Experiments, sample space, events and set operations. Axioms and consequences. Classical probability. Counting: product rule, permutations, combinations. Geometric probability. | – (1.3 for counting) |
| L2 | Wed 11 Nov (2) | Conditional probability, multiplication rule, independence of events (gambler's fallacy). Law of total probability, Bayes' theorem. | 2812–2846 |
| L3 | Wed 18 Nov (2) | Discrete random variables: PMF, CDF, expectation and variance with their properties. Bernoulli, binomial. | 117–427, 429–530 |
| L4 | Wed 25 Nov (2) | Geometric, hypergeometric, Poisson (and the Poisson approximation to the binomial). Continuous random variables: density, CDF, E and Var. Uniform. | 530–692 |
| L5 | Wed 2 Dec (2) | Exponential distribution, memorylessness. Normal distribution: standardization (linear transformations), Φ table (book appendix), quantiles, the 3σ rule. | 693–1025 |
| L6 | Wed 9 Dec (2) | Joint distributions (discrete tables): marginals, conditionals, independence of random variables. Expected value of a function of two variables, linearity of E. Covariance, correlation, variance of a sum. Two-asset portfolio. Sums of n independent variables, the sample mean (E X̄ = μ, SD σ/√n), sum of independent normals is normal (statement + idea). | – |
| L7 | Wed 16 Dec (1 slot) | Chebyshev inequality (Markov folded into its proof), LLN, CLT, normal approximation to the binomial with continuity correction. Builds on L6's sample mean and sums of independent variables. | 1027–1393 |

| Seminar | Dates (G1/G2/G3) | Problems on | Ref. tasks |
|---|---|---|---|
| S1 | 14 Nov | L1: counting, classical and geometric probability | 1.3 |
| S2 | 21 Nov | L2: conditional probability, total probability, Bayes | – |
| S3 | 27 Nov | L3: discrete random variables, E, Var, binomial | 2.2–2.5, 1.7, 3.3 |
| S4 | 28 Nov | L4 (discrete part): geometric, hypergeometric, Poisson | 1.8, 3.9, 3.11, 6.2, 6.3 |
| S5 | 3 Dec | L4 (continuous part) and L5 (exponential): densities, uniform, exponential | 1.10, 3.12, 3.14 |
| S6 | 5 Dec | L5: normal | 1.9, 3.15, 3.16, bank example 798 |
| S7 | 10 Dec | L6: joint tables, covariance, correlation | – |
| S8 | 12 Dec | L6: variance of sums, portfolio, review of L3–L6 | 6.1 |
| S9 | 19 Dec (G1, G2) / 17 Dec (G3) | L7: Chebyshev, LLN, CLT, normal approximation | 4.1–4.4, 9.2, 9.4 |
| S10 | same day as S9, second slot | **Midterm** (the last seminar of every group) | – |

L7 falls only 1–3 days before S9, so S9 has to use L7 material immediately.

Midterm (confirmed Dec 2026): S10 is the last seminar of every group and it is the midterm. G3 has S9 and S10 on Thu 17 Dec (14:40 and 16:20, room 4311). G1 has them on Sat 19 Dec (11:10 and 13:00, room 3315) and G2 on Sat 19 Dec (14:40 and 16:20, room 3315). S10 is one 80-minute slot. It covers L1–L7.

## Module 3: statistics (Jan–Mar 2027, timetable pending)

All eight topics are in. If module 3 has fewer lecture days than topics, items 1 and 2 share a lecture.

| # | Topic | Ref. |
|---|---|---|
| 1 | Data and samples: population against sample, sample mean and variance (n against n−1), empirical CDF, quantiles, histogram, boxplot | 1394–1734 |
| 2 | Sampling distributions: X̄ and its standard error, χ², t and F (definitions and use, no derivations) | (4260 names them) |
| 3 | Point estimation: unbiasedness, consistency, MSE and efficiency. Method of moments. Maximum likelihood (Bernoulli, Poisson, exponential, normal). | 1735–2676 |
| 4 | Confidence intervals: mean with σ known and unknown, proportion, variance; choosing the sample size | – |
| 5 | Hypothesis testing: H₀/H₁, type I/II errors, significance, p-value, power; z- and t-tests for a mean, test for a proportion | – |
| 6 | Two samples: independent and paired t-tests, two proportions (A/B tests), F-test for variances | – |
| 7 | Chi-square tests: goodness of fit, independence in contingency tables | – |
| 8 | Correlation and simple linear regression (OLS, interpreting the slope, t-test on the slope) | (1024 stray) |

## Decisions

- Audience (Nov 2026): first-year students, weaker in maths than planned (CLAUDE.md, "This class"). From L03 on, fewer examples per lecture and every new notation explained. L4 needs a short refresher on integrals before the first density, which makes the L4 row heavy: decide what moves (e.g. hypergeometric to S4 only, or exponential to L5) before writing L4. Decided (Nov 2026): the exponential and memorylessness moved to L5; the hypergeometric stays in L4 as a short section, with no S4 problem.

- L6/L7 split (Dec 2026): L7 is a single 80-minute slot, so L6 (two slots) also takes sums of n independent variables, the sample mean (E X̄ = μ, SD σ/√n) and "a sum of independent normals is normal" (statement and idea). L7 keeps Chebyshev (with Markov inside its proof), the LLN, the CLT and the normal approximation to the binomial with continuity correction.
- Quizzes: 4 online quizzes in module 2 and 4 in module 3 (5% each block). Dates and topics not fixed yet. Drafted privately in `assessment/quizzes/`.
- No homework.
- Regression is part of module 3.
- Midterm: S10, last seminar of each group (G3 17 Dec, G1 and G2 19 Dec). Confirmed Dec 2026.
