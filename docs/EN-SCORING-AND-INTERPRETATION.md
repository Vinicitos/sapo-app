# How to measure, score and interpret SAPO results

A practical guide to SAPO (Security Awareness Program Open-source), usable without running the application. It documents the implemented calculations and their limits. All numerical examples are fictitious.

[Versão em português](PT-SCORING-AND-INTERPRETATION.md) · [Complete questionnaire](EN-MATURITY-QUESTIONS.md)

## 1. Distinguish the measures

| Measure | Meaning | Interpretation |
|---|---|---|
| Questionnaire progress | Answered questions out of 73 | 73/73 means fully answered, not maximum maturity. |
| Reported completion | Questions answered Yes or Complete | A count of declared practices, not a weighted score or proof of effectiveness. |
| Domain maturity | Response points normalized to 0–5 | Higher means more points under the approved criteria. |
| Optional overall maturity | Aggregation of four domains | Depends on the selected aggregation; there is no overall maturity band. |
| Campaign rates | Events or completions among known observations | Read with period, population and coverage. |
| Operational risk index | Clicks, reporting and training completion combined on a 0–100 scale | Lower is better within this local rule; it is not incident probability. |

Maturity describes the structure and practices of the **security awareness program**. It does not measure all organizational risk, individual knowledge or every employee's actual behavior. Increasing training completion does not automatically change the maturity score.

## 2. Prepare the assessment

Define scope, assessment date, respondents and reviewers. Read each question together with its description. Agree on evidence standards, such as approved documents, execution records, assigned responsibilities and reports.

Descriptions provide context rather than a complete rubric for selecting every level. The application does not automatically infer a response from evidence. A draft policy, for example, does not demonstrate approval, communication or implementation. Describe the evidence and its limits rather than choosing a favorable answer based on future plans.

The instrument contains 15 main questions and 58 subquestions. Answer each separately. Evidence text and the four optional domain observations do not add points; longer explanations or more documents do not earn additional points.

## 3. Convert responses to points

The current local proposal uses these scales. English labels correspond to the application translation; stored response values remain unchanged.

| Question type | Response | Points |
|---|---|---:|
| Main | No | 0 |
| Main | Partial | 1 |
| Main | Median | 2 |
| Main | Mostly | 3 |
| Main | Complete | 4 |
| Subquestion | No | 0 |
| Subquestion | Yes | 1 |

Main questions and subquestions contribute **simultaneously**. Each main question allows up to 4 points; each binary question, 1. Do not average question families or replace subquestion answers with the main answer. These numbers do not establish that Partial is a verified measurement of 25% implementation.

A missing answer is not silently assigned zero and prevents final scoring. There is no implemented Not applicable rule that removes an item from the denominator. Resolve applicability before completing the assessment; do not select No or Complete merely to unlock a result.

## 4. Calculate domain scores

`Domain score = points obtained / domain maximum × 5`

| Domain | Main questions × 4 | Subquestions × 1 | Maximum |
|---|---:|---:|---:|
| Governance | 4 × 4 = 16 | 16 × 1 = 16 | 32 |
| People and Culture | 3 × 4 = 12 | 11 × 1 = 11 | 23 |
| Technical Management | 4 × 4 = 16 | 19 × 1 = 19 | 35 |
| Metrics and Indicators | 4 × 4 = 16 | 12 × 1 = 12 | 28 |
| Total | 60 | 58 | 118 |

With all 20 Governance items answered and 16 points obtained: `16 / 32 × 5 = 2.50`. This is half the available domain points; it does not mean the organization is 50% secure.

Normalization puts all domains on the same 0–5 display scale, while their raw maxima remain different. Calculate from original values and round only for presentation. The application preserves precision and normally displays up to two decimal places.

## 5. Interpret domain bands

These are the **current local proposed bands**, requiring organizational review and approval. The intervals are inclusive and apply to **raw points**, before normalization. A completed assessment uses its preserved approved policy.

| Domain | Incomplete | Partial | Median | Mostly | Complete |
|---|---:|---:|---:|---:|---:|
| Governance | 0–8 | 9–17 | 18–25 | 26–31 | 32 |
| People and Culture | 0–7 | 8–14 | 15–20 | 21–22 | 23 |
| Technical Management | 0–10 | 11–20 | 21–30 | 31–34 | 35 |
| Metrics and Indicators | 0–7 | 8–14 | 15–20 | 21–27 | 28 |

The Governance example is Partial at 16 raw points, with a displayed score of 2.50/5. Do not apply universal bands such as 2–3 = Median: each domain has its own limits. Complete means maximum points under the declared answers and rules, without certifying effectiveness or compliance.

The proposal addresses discrepancies in the original reference, including a Metrics table that indicated 26 while the questions allow 28. See the [methodology review](METHODOLOGY-REVIEW.md), in Portuguese. Local approval does not publish an official framework methodology.

## 6. Choose overall aggregation

| Application option | Calculation | Consequence |
|---|---|---|
| Domains only | No overall score | Four separate scores. |
| Equal weight per domain | Sum of the four exact domain scores / 4 | Each domain contributes equally. |
| Proportion of points | Total points obtained / total available points × 5 | Domains with larger maxima contribute more. |

Example with every question answered:

| Domain | Points | Displayed score |
|---|---:|---:|
| Governance | 16/32 | 2.50 |
| People and Culture | 12/23 | 2.61 |
| Technical Management | 21/35 | 3.00 |
| Metrics and Indicators | 14/28 | 2.50 |

- Equal domain weights: `(16/32 × 5 + 12/23 × 5 + 21/35 × 5 + 14/28 × 5) / 4 ≈ 2.65`.
- Proportion of points: `(16 + 12 + 21 + 14) / 118 × 5 ≈ 2.67`.

Both are correct under their respective rules. Changing aggregation between cycles does not demonstrate program improvement. There is no overall Incomplete/Complete classification; bands apply to domains. An overall average may hide an important domain weakness.

## 7. Follow the application workflow

1. Answer the questions and save progress. Review evidence and question/description discrepancies, including question 4.4 noted in the [questionnaire](EN-MATURITY-QUESTIONS.md).
2. Choose **Review and submit assessment**. Confirmation explains that initial answers will be locked; canceling returns to editing.
3. In **Results**, review criteria, confirm applicability and explicitly select aggregation. The organization approves its local policy.
4. Complete and preserve the result. The application keeps the inputs, criteria, responsible person and calculation date.
5. Read all four domains in the radar chart and cards. Use evidence and context to prioritize improvements rather than simply choosing the lowest number.
6. Review suggested action-plan tasks for answers other than Yes/Complete. Assign owners, deadlines and completion evidence. Administrative priority is not a calculated risk score.

## 8. Interpret evolution

**Initial** shows the preserved assessment result. **Current** incorporates recorded reassessments under the same criteria. The displayed date identifies the corresponding observation. Current does not rewrite the initial answers.

Completing a task does not automatically change a score. Reassess the related question with a new answer and evidence after implementing improvements. Several questions can be recorded together in Evolution: a batch creates one R1, R2… cycle and one point per domain on the line charts. Earlier individual records remain separate.

Scores can rise, remain stable or fall. A lower score may reflect regression or more rigorous assessment; investigate the cause. On the radar chart, distance from the center reflects a higher score, but polygon area is not an additional score. Each line-chart point is a recorded cycle, not proof that a task caused the change.

Before comparison, check questionnaire version, criteria, aggregation, scope, evidence quality and assessment conditions. A shared 0–5 scale does not make different instruments automatically comparable.

## 9. Measure campaigns with denominators and coverage

Event rates include only In progress and Completed campaigns. Planned, Blocked and Archived campaigns do not enter those measurements. The campaign-type distribution instead includes all non-archived campaigns, including planned and blocked campaigns.

| Indicator | Calculation |
|---|---|
| Click rate | Confirmed clicks / known click results among participations with confirmed delivery × 100 |
| Reporting rate | Confirmed reports / known report results among participations with confirmed delivery × 100 |
| Opening rate | Confirmed openings / known opening results among participations with confirmed delivery × 100 |
| Training completion | Confirmed completions / known completion results × 100 |
| Measurement coverage | Known observations / observations eligible for that measurement × 100 |

Ten participations have confirmed delivery. Eight click results are known, with six positive. **Click rate = 6/8 = 75%; coverage = 8/10 = 80%.** The two unknown observations are not treated as No. Without a known denominator, the result is Not measured rather than 0%.

One person in three campaigns may contribute three participations. Do not confuse participations with unique people. Aggregate positive and known counts: 2/4 and 1/6 combine to 3/10 = 30%, rather than the simple average of percentages. Recorded training completion does not necessarily demonstrate learning.

The phishing performance ranking averages `(100 − click rate)` and `reporting rate`, requiring both. Training rankings use completion. Higher is better in these rankings. Exposure, sample size and campaign difficulty limit comparisons. See the [campaign indicators guide](EN-CAMPAIGN-INDICATORS.md).

## 10. Interpret operational risk

For each person with all three dimensions measured within the selected period:

`Index = (click rate + (100 − reporting rate) + (100 − training completion rate)) / 3`

At 20% clicks, 40% reporting and 80% completion: `(20 + 60 + 20) / 3 ≈ 33.3/100`. **Lower is better** under this local rule. If any dimension is unknown, there is no individual score; do not substitute zero.

The organization index is the mean of eligible people's scores, not all participations. Report how many people were measured: two scored people out of ten registered means 20% coverage. Their score does not describe the other eight.

There are no official low/medium/high bands for this index. It is not incident probability, does not change maturity, and must not determine automatic sanctions. See [risk interpretation](EN-RISK-INTERPRETATION.md).

## 11. Present results and decide actions

| Record | Information needed |
|---|---|
| Instrument and criteria | Questionnaire and approved policy |
| Period and scope | Assessment date/cycle, campaigns and included population |
| Calculation basis | Points/maxima or positives/known observations; unknown counts |
| Result and reference | Initial and Current, dates and comparable aggregation |
| Evidence and limits | Supporting records and unverified conditions |
| Decision | Action, owner, deadline and reassessment criteria |

Present domains separately and link priority gaps to actions. Set local targets from the baseline and organizational needs. This guide's examples are not universal targets or approved thresholds.

## Project sources

- [Proposed scales and bands](../backend/app/modules/maturity/policy.py), [scoring and preserved results](../backend/app/modules/maturity/results.py), and [reassessments](../backend/app/modules/maturity/evolution.py).
- [Campaign indicators, rankings and operational risk](../backend/app/modules/awareness/campaign_services.py).
- [Methodology](ASSESSMENT.md), [methodology review](METHODOLOGY-REVIEW.md), and [Assessment pillars](ASSESSMENT-PILLARS.md), currently in Portuguese.
- [Program review and next cycle](EN-PROGRAM-REVIEW.md).
