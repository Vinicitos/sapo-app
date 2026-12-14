# Risk scores and bands for people and departments

**Local SAPO guide — risk-guides-v1.** This guide explains the existing operational index and the local classification added to the application. These bands are local prioritization criteria, not official framework classifications, incident probabilities or automatic disciplinary criteria.

## What the index represents

The index combines three observed results: phishing clicks, reporting and training completion. Its scale is **0–100; lower is better** within this rule. It is separate from maturity scores, incident severity and a complete organizational risk assessment.

Training completion alone does not establish competence. The index does not include impacts, assets, all technical controls or campaign difficulty. QR scans, replies, attachments, macros, data entry and bounces have their own recorded events but do not add weights to this calculation.

## 1. Select observations

- Use the period selected in Awareness campaigns.
- Only **In progress** and **Completed** campaigns contribute. Planned, Blocked and Archived campaigns do not.
- Clicks and reports use known results among confirmed deliveries. Older confirmed-send records retain their delivery interpretation.
- Training uses known completion results: Completed or Not completed. Not measured does not mean Not completed.
- Each participation is an observation. Within a dimension, sum positive results and divide by all known results; do not average campaign percentages.

See [indicators and denominators](EN-CAMPAIGN-INDICATORS.md) for collection details.

## 2. Calculate an individual score

`C = confirmed clicks ÷ known click results with delivery × 100`

`R = confirmed reports ÷ known report results with delivery × 100`

`T = confirmed completions ÷ known training results × 100`

`Individual index = (C + (100 − R) + (100 − T)) ÷ 3`

The three dimensions have equal weights. A zero denominator means an unknown rate: the person is **Not measured**, with no score or risk band. Never replace missing observations with zero.

| Fictitious example | Clicks C | Reports R | Completion T | Calculation | Index | Band |
|---|---|---|---|---|---|---|
| Person A | 10% | 70% | 80% | (10 + 30 + 20) ÷ 3 | 20 | Low |
| Person B | 40% | 50% | 70% | (40 + 50 + 30) ÷ 3 | 40 | Medium |
| Person C | 70% | 10% | 40% | (70 + 90 + 60) ÷ 3 | 73.33… | High |
| Person D | 10% | Not measured | 80% | One unknown dimension | Not measured | Not measured |

## 3. Apply local bands

| Band | Exact condition | Suggested interpretation |
|---|---|---|
| Low | 0 ≤ index < 30 | Monitor and maintain educational reinforcement |
| Medium | 30 ≤ index < 60 | Investigate gaps and prioritize support |
| High | 60 ≤ index ≤ 100 | Prioritize contextual analysis and educational intervention |
| Not measured | Any of the three dimensions is unknown | Complete collection before classifying |

**30 is Medium; 60 is High.** Classification uses the calculated value before display rounding. Bands are versioned as `sapo-operational-risk-bands-v1`; the formula remains `sapo-operational-risk-v1`. These implemented local criteria can be revised in a new version.

The [earlier interpretation guide](EN-RISK-INTERPRETATION.md) remains applicable to the formula and its limitations. This edition adds local bands and department scores. It does not establish official framework bands.

## 4. Calculate department and company risk

A department receives the **simple average of available individual scores** for people currently assigned to it. People missing any dimension are excluded from that average and are not classified as low risk. A department with no scored people is Not measured. Department scores use the same band boundaries as individual scores.

Example: a department with A = 20, B = 40 and D = Not measured receives `(20 + 40) ÷ 2 = 30`, or **Medium**. D's missing score does not lower the average. Taking more campaigns does not increase a person's weight in the department average.

The company uses the average of all scored people, not the average of department averages. Departments with one and ten scored people do not have equal weight simply because they are two departments.

The risk view groups people by their **current registered department**. Historical campaign rankings continue using participation snapshots; these are different perspectives. The year filter selects campaign dates and does not reconstruct historical employee assignments.

## 5. Read the screen and decide actions

- Tiles count people and departments in each band. Not measured counts are separate.
- Tables show scores and classifications without a Coverage column. The total number of scored people remains visible to contextualize the company average.
- Click Name or Department for alphabetical order, or Score or Risk for numeric order. Click again to reverse direction. Missing scores stay last in either direction.
- Compare similar periods, audiences and campaign difficulty. Verify data quality before attributing changes to learning.
- Use results for guidance, campaign design, support and reassessment. Do not treat the index as a permanent personal characteristic or an automatic disciplinary decision.

For additional analysis, see the [indicator catalog](EN-INDICATOR-CATALOG.md) and [program review](EN-PROGRAM-REVIEW.md).
