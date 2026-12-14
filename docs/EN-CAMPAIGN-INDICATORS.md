# Read campaign indicators and their coverage

**SAPO supporting guide — version program-guides-v1.** These definitions describe the current application. They establish no universal targets, official bands or complete knowledge assessment methodology.

## Purpose and preparation

Use numbers to decide improvements without treating missing data as success or failure. The program owner selects the period, measurement owners check sources and exceptions, and management receives context and limitations.

Before interpreting dashboards, check audience, period, campaign type, status, sources and unknown results. Events are entered manually. Planned, Blocked and Archived are excluded from measurements; In progress and Done are included. Campaign mix includes all non-archived campaigns in the period, including planned and blocked campaigns: its population differs from event rates.

## SAPO definitions

| Indicator | Calculation and unit |
|---|---|
| Phishing mix | Non-archived phishing campaigns / non-archived campaigns × 100. |
| Training mix | Non-archived training campaigns / non-archived campaigns × 100. |
| Click rate | Positive clicks / known click results among participations with confirmed delivery × 100. |
| Reporting rate | Positive reports / known report results among participations with confirmed delivery × 100. |
| Open rate | Positive opens / known open results among participations with confirmed delivery × 100. |
| Training completion | Positive completions / known completion results × 100. |
| Training bars | Registered participations and confirmed completions in measured campaigns. |

Each campaign participation is an observation. A person in three campaigns can count three times; participation counts are not unique-person counts. Phishing bars show confirmed event counts, not percentages. Do not add opens, clicks and reports as if they were different people.

## Coverage and examples

Not measured is unknown, unlike No. Without a known denominator, the rate remains Not measured rather than 0%.

**Fictional example:** ten participations have confirmed delivery. Click results are known for eight: six Yes and two No. Click rate is 6/8 = 75%; click measurement coverage is 8/10 = 80%. The other two were not treated as No. Check each event's known results: report coverage may differ from click coverage.

To consolidate campaigns, SAPO adds positive and known results. Campaign A with 2/4 clicks and B with 1/6 yield 3/10 = 30%, not the simple mean of 50% and 16.7%. Preserve denominators when comparing periods.

## Charts and rankings

Lines show campaign rates ordered by date and identifier. Spacing represents sequence rather than continuous time. Missing measurements interrupt a line; one point establishes no trend.

Phishing rankings combine non-click and reporting rates; training rankings use completion. Departments reflect the affiliation preserved in campaign records. These are not official competence classifications: exposure, sample and scenario differences limit comparisons, and ties establish no performance difference.

## Suggested tracking record

Record indicator, objective, period, audience, source, numerator, denominator, unknown results, validation owner, context and decision. Set local targets from a baseline; do not turn an illustrative percentage into a framework requirement.

Read [risk interpretation](EN-RISK-INTERPRETATION.md), [program review](EN-PROGRAM-REVIEW.md) and [educational phishing](EN-PHISHING-CAMPAIGNS.md).
