# Interpret the operational risk index

**SAPO supporting guide — version program-guides-v1.** This index is the application's local rule, identified as sapo-operational-risk-v1. It is neither an official framework method, a reproduction of a vendor algorithm nor a probability of compromise.

## Purpose and owners

Identify where to investigate support needs and data quality. The program owner checks period and measurements, Security examines context and difficulty, and managers support improvements. Restrict individual results to people who need them for guidance and follow-up.

The index does not measure total organizational risk by itself: it omits many assets, impacts, technical controls, threats and working conditions. Training completion represents measured participation rather than an automatic demonstration of competence.

## Application calculation

For each person in the selected period:

`index = (click rate + (100 − reporting rate) + (100 − training completion rate)) / 3`

Rates use the known-result denominators described in the [indicator guide](EN-CAMPAIGN-INDICATORS.md). Only In progress and Done campaigns contribute measurements. A person needs all three measured dimensions to receive a score. With one or two, the score is Not measured and coverage shows how many dimensions exist.

Values range from 0 to 100; lower is better within this rule. The organization receives the equal-person mean among eligible people, not the mean of all participations. Overall coverage is people with scores relative to the available registered audience. Period filters affect observations without turning people lacking observations in that period into low risk.

## Fictional examples

- Clicks 20%, reports 40% and completion 80% produce (20 + 60 + 20)/3 ≈ 33.3.
- If reporting is unknown, the same person receives no score. Do not substitute zero for unknown data.
- If two people score 33.3 and 80, their mean is approximately 56.7. With ten registered people, only 2/10 have scores: coverage is 20%, and the value does not adequately describe the other eight.

These numbers illustrate calculations, not classification limits. This index has no official low, medium or high bands.

## Interpretation steps

1. Check period, people with scores and coverage of each rate.
2. Check audience changes, participation volume, sources and campaign difficulty.
3. Review each dimension before choosing actions. Identical averages can hide different needs.
4. Discuss barriers privately and provide support or program adjustments.
5. Record action, owner, deadline and how to evaluate results under comparable conditions.

If a score falls because people with missing measurements leave the eligible set, do not declare improvement across the program. Composition and coverage changes accompany every comparison. A person can click and then report; preserve both events.

## Limits and decision record

Do not use an index or ranking for automatic sanctions, hiring or access decisions. [Annex A](EN-AWARENESS-ACCOUNTABILITY.md) separates learning support from noncompliance review. Real incidents require their own assessment and response.

Document rule version, period, coverage, context, limitations and actions. The index does not change maturity. Future methodology changes need explicit versioning and comparability review without rewriting prior results as if the rule were unchanged.

Continue with [program review](EN-PROGRAM-REVIEW.md).
