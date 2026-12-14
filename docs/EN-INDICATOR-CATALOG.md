# SAPO indicator catalog

**Supporting guide — version indicator-catalog-v1.** Defines 48 indicators for maturity, actions, campaigns, learning, coverage and risk. New definitions are adaptable program suggestions, not published official criteria, universal targets or features automatically enabled by reading this document.

[Versão em português](PT-INDICATOR-CATALOG.md) · [Scoring and interpretation](EN-SCORING-AND-INTERPRETATION.md) · [Indicators and coverage](EN-CAMPAIGN-INDICATORS.md)

## Using the catalog

Select indicators that support a concrete decision. Before collecting data, define the owner, audience, period, source, objective and calculation rule. A favorable direction describes the expected reading under comparable conditions; it does not justify improving a number at the expense of quality.

| Availability | Meaning |
|---|---|
| Current | SAPO already calculates or displays the measure through its API or interface; some results are available only in campaign details. |
| Derivable | Existing records support further calculation after checking scope and data quality. This catalog does not add that calculation to dashboards. |
| New collection | Requires additional structured data, such as per-person timestamps, individual deadlines or knowledge tests. Not automatically calculated. |

**Measures:** count = number of items; % = proportion from 0 to 100; points = specified scale; p.p. = difference between percentages; time = seconds, minutes, hours or days, with an explicit unit. **Direction:** higher is better, lower is better, or contextual when an increase or decrease alone does not indicate success.

### Shared rules

- Not measured does not mean No. A zero denominator produces **Not measured**, never 0%. Publish the numerator, denominator and unknowns alongside the rate.
- Observed rates include In progress and Completed campaigns. Planned, Blocked and Archived campaigns are excluded. Counts and campaign mix include non-archived campaigns, including planned and blocked ones.
- A participation is one person in one campaign. A person in three campaigns may count three times. Only indicators explicitly defined as unique people deduplicate the employee.
- Phishing events use participations with confirmed delivery and a known result for the event. The legacy `sent` field represents confirmed delivery when `delivered` is absent. A recorded delivery does not prove human reading.
- Aggregate compatible numerators and denominators; do not take an unweighted average of percentages from differently sized groups. The average of individual indices in R02 is a separate, explicit rule.
- Compare scope, version, observation window, campaign difficulty and coverage. Fewer clicks alongside more unknown results do not demonstrate improvement.
- Targets and minimum sample sizes are documented local decisions. The **more than 50%** threshold below addresses the requested view; it is not an official risk band.

## 1. Program maturity

Source: versioned assessment answers and results. Suggested owner: program lead, with evidence review. Calculate at each assessment and reassessment.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| M01 · Questionnaire progress | Know whether the diagnosis is ready for review. | Answered questions ÷ 73 × 100 for the current questionnaire. | % | Higher is better for completing collection. | Current |
| M02 · Declared completion | Show how many practices are declared complete. | Count Yes or Complete answers; for a percentage, divide by questions in scope × 100. Disclose questionnaire progress. Not the weighted score. | Count; % derivable | Higher is better, subject to evidence. | Current as a count |
| M03 · Raw domain points | Keep an auditable basis for the score. | Sum of points under the approved policy; local maxima are 32, 23, 35 and 28. Do not finalize scoring with missing answers. | Raw points | Higher is better within the same domain and rule. | Current |
| M04 · Domain score | Identify priorities across the four domains. | Earned points ÷ domain maximum × 5. | Points 0–5 | Higher is better, with evidence. | Current |
| M05 · Optional overall score | Summarize without hiding individual domains. | Average of four domain scores or total points ÷ 118 × 5, according to the approved option. Domains only produces no overall score. | Points 0–5 | Higher is better under the same aggregation. | Current |
| M06 · Domain change | Check change between Initial, Current and R1, R2… cycles. | Later score − earlier score, using the same instrument and criteria. Source points are in history; the difference can be calculated separately. | Difference in points | Higher is better; investigate negative values. | Derivable |

Maturity measures declared and assessed program practices. It is not an incident probability. Local bands, scales and exceptions are in the [scoring guide](EN-SCORING-AND-INTERPRETATION.md); this catalog does not modify them.

## 2. Actions and program execution

Source: action plan tasks and schedules. Suggested owners: task owners and program coordinator. Review weekly or monthly as appropriate to the cycle.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| A01 · Action completion | Track execution of improvements. | Completed actions ÷ actions in the cycle scope × 100; retain the reference scope and explain exclusions. | % | Higher is better, with completion evidence. | Derivable |
| A02 · Overdue actions | Detect delays needing support or decisions. | Open actions with a deadline before the cutoff date ÷ open actions with a defined deadline × 100. Also publish actions without deadlines. | % and count | Lower is better. | Derivable |
| A03 · Questions reassessed after action | Verify that implementation led to diagnostic review. | Questions with a completed action and a subsequent reassessment ÷ questions with a completed action × 100; check history order. | % | Higher is better for closing verification; does not guarantee a score increase. | Derivable |
| A04 · Schedule execution | Check whether planned work is happening. | Completed steps ÷ planned steps in scope × 100. Count leaves: a task without subtasks, or each subtask, avoiding parent/child duplication. | % | Higher is better; review relevance and quality. | Derivable |

## 3. Campaigns and phishing events

Source: manual campaign records and participant outcomes. Suggested owner: campaign operator, validated by the program lead. Check during execution and at closure. Confirmed event counts also appear in campaign details; a participant may have several events.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| C01 · Registered campaigns | Understand program volume and composition. | Number of non-archived campaigns in the period. Does not mean executed campaigns. | Count | Contextual. | Current |
| C02 · Phishing campaign share | Check planning balance. | Non-archived phishing campaigns ÷ all non-archived campaigns × 100. | % | Contextual; more phishing does not ensure effectiveness. | Current |
| C03 · Training campaign share | Check planning balance. | Non-archived training campaigns ÷ all non-archived campaigns × 100. | % | Contextual. | Current |
| C04 · Confirmed deliveries | Understand observed exposure to the simulation. | Participations with delivery Yes. Details also provide counts for opens, clicks, QR, replies, attachments, macros, data, reports and bounces. | Count | Contextual; volume does not measure learning. | Current |
| C05 · Delivery rate | Identify distribution problems. | Delivery Yes ÷ known delivery results × 100. | % | Higher is better for distribution quality. | Current, details/API |
| C06 · Delivery failure | Avoid interpreting technical failures as behavior. | Bounce Yes ÷ known bounce results × 100. Not automatically 100 − delivery rate because coverage may differ. | % and count | Lower is better. | Current, details/API |
| C07 · Open rate | Understand observed message reach. | Open Yes ÷ known open results with confirmed delivery × 100. | % and count | Contextual; an open does not prove human interaction or failure. | Current |
| C08 · Click rate | Identify support needs around simulated links. | Click Yes ÷ known click results with confirmed delivery × 100. | % and count | Lower is better in comparable simulations. | Current |
| C09 · Report rate | Track use of the reporting channel. | Report Yes ÷ known report results with confirmed delivery × 100. | % and count | Higher is better while preserving triage quality. | Current |
| C10 · Simulated QR scan rate | Identify QR exposure in campaigns. | QR scan Yes ÷ known QR results with confirmed delivery × 100. Apply only to relevant scenarios. | % and count | Lower is better in the simulated scenario. | Current, details/API |
| C11 · Message reply rate | Assess replies to the simulated sender. | Reply Yes ÷ known reply results with confirmed delivery × 100. | % and count | Lower is better when replying represents simulated exposure. | Current, details/API |
| C12 · Attachment open rate | Guide support around simulated attachments. | Attachment opened Yes ÷ known attachment results with confirmed delivery × 100. | % and count | Lower is better in the simulated scenario. | Current, details/API |
| C13 · Macro enablement rate | Identify simulated exposure involving additional execution. | Macro enabled Yes ÷ known macro results with confirmed delivery × 100. Do not limit the denominator to attachment openers without renaming the measure. | % and count | Lower is better. | Current, details/API |
| C14 · Data submission rate | Identify simulated interactions needing priority support. | Submitted data Yes ÷ known results for that event with confirmed delivery × 100. Do not collect real passwords to produce this measure. | % and count | Lower is better. | Current, details/API |

Do not add event counts to obtain affected people. Someone who clicked, submitted data and reported is still one person. Inspection tools may affect events: validate sources and limitations before attributing human behavior. Current records are manual, without automatic sending or integrations.

## 4. Training and learning

Current source: campaign participants and completion Yes/No/Not measured. Deadlines, duration and learning require additional collection. Suggested owners: training coordinator and department leads. Calculate per cohort and at period close.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| T01 · Registered participations | Understand assigned training audiences. | Number of participations in measured training campaigns; does not deduplicate people across campaigns. | Count | Contextual. | Current |
| T02 · Confirmed completions | Understand recorded participation volume. | Participations with completion Yes. | Count | Higher is better within the same assigned audience. | Current |
| T03 · Completion rate | Detect participation barriers. | Completion Yes ÷ known completion results × 100. Does not prove learning. | % | Higher is better, considering quality and coverage. | Current |
| T04 · Confirmed non-completion | Size support and rescheduling needs. | Completion No ÷ known completion results × 100. Do not treat Not measured as No. | % and count | Lower is better. | Derivable; count currently in details |
| T05 · On-time completion | Check whether learning happens when needed. | Participations completed by deadline ÷ participations with elapsed deadlines and known timing outcomes × 100. | % | Higher is better. | New collection: per-person deadline and completion |
| T06 · Time to completion | Identify access barriers or workload issues. | Median of completion − assignment among completions with valid timestamps; disclose non-completers separately. | Time | Contextual; very fast completion may indicate superficial participation. | New collection: per-person timestamps |

## 5. Local indices and rankings

Source: observed rates for the period; suggested owner: program analyst. Review monthly or per cycle. The current formula is `sapo-operational-risk-v1`; there are no official low/medium/high bands.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| R01 · Individual operational risk index | Combine three signals to prioritize support. | (Click% + 100 − report% + 100 − completion%) ÷ 3. Requires all three individual rates. | Points 0–100 | Lower is better under this local rule. | Current |
| R02 · Company index | Track people with complete measurements. | Average of known individual indices; never fill missing people with zero. | Points 0–100 | Lower is better with comparable coverage and composition. | Current |
| R03 · Index coverage | Make representation explicit. | People with an index ÷ people in the queried set × 100; the dashboard provides both counts. | % | Higher is better for collection representativeness. | Derivable from current counts |
| R04 · Phishing performance | Track positive dimensions in individual or department rankings. | (100 − click% + report%) ÷ 2, requiring both rates. For departments, pool observations per event first. | Points 0–100 | Higher is better; contextualize different samples. | Current |
| R05 · Training performance | Identify participation needs by person or department. | Group completion rate, with numerator and denominator. | % | Higher is better. | Current |

These indices are not incident probabilities, competency certifications or grounds for automatic sanctions. They do not change maturity scores. See [risk interpretation](EN-RISK-INTERPRETATION.md).

## 6. Measurement quality and reach

Source: known outcomes, participations and employee records. Suggested owner: data steward. Check at every closure and whenever sources change.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| Q01 · Per-event coverage | Know whether a rate represents its eligible audience. | Known event outcomes ÷ eligible participations × 100. For click/report, eligible participations have confirmed delivery; for completion, they are assigned to measured training. | % | Higher is better. | Derivable |
| Q02 · Unknown outcomes | Find collection and reconciliation gaps. | Eligible participations without a result ÷ eligible participations × 100, per event and window. | % and count | Lower is better without inventing No. | Derivable |
| Q03 · Unique-person reach | Know whether the program covers the intended population. | Eligible people reached at least once ÷ eligible people in scope × 100. Phishing requires delivery; training uses assignment with completion separate. | % and count | Higher is better within a defined audience. | Derivable if records reproduce the period audience; otherwise needs history |

## 7. Additional proposed indicators

These measures extend the analysis. **They are not on current dashboards.** Validate sources, fields and additional criteria before use. Suggested owner: program coordinator with reporting and data teams. Calculate per campaign; consolidate monthly/quarterly only where comparable.

| ID / Indicator | Why collect it | Calculation / definition | Measure | Direction | Availability |
|---|---|---|---|---|---|
| N01 · Time to first report | Assess how soon the channel can alert the team. | First valid campaign report − first confirmed campaign delivery, using actual timestamps. | Time | Lower is better with comparable audiences, timing and windows. | New collection |
| N02 · Individual reporting time | Avoid having the fastest participant represent the whole campaign. | Median of each person's first valid report − their first delivery in the campaign. Also disclose report rate. | Time | Lower is better among comparable reporters. | New collection |
| N03 · Report before interaction | Check whether the alert precedes simulated exposure. | People reporting before their first exposure interaction ÷ reporters with a known event sequence × 100. | % | Higher is better. | New collection |
| N04 · Affected people by department | Locate support needs without adding events from the same person. | Unique people with at least one exposure interaction ÷ unique people with a known composite result and delivery in the department × 100, per campaign. | % and count | Lower is better with explicit coverage. | Derivable |
| N05 · Departments with more than 50% affected | Prioritize departments with concentrated observed exposure. | Count departments whose N04 rate is strictly greater than 50%; publish affected, known and eligible counts per department. | Count | Lower is better with the same departments and data quality. | Derivable |
| N06 · Share of departments above 50% | Track concentration across assessable departments. | N05 departments ÷ departments with a positive N04 denominator × 100. Disclose unmeasured departments separately. | % | Lower is better with stable composition and coverage. | Derivable |
| N07 · Repeated exposure | Guide continuing support rather than repeated generic actions. | People exposed in at least two campaigns ÷ people with known composite outcomes in at least two comparable campaigns × 100, in a defined window. | % | Lower is better. | Derivable |
| N08 · Repeated non-completion | Identify persistent participation barriers. | People with completion No in at least two training campaigns ÷ people with known completion in at least two comparable training campaigns × 100. | % | Lower is better; not equivalent to lateness without individual deadlines. | Derivable |
| N09 · Knowledge gain | Distinguish participation from observed learning. | Average of post-test − pre-test percentage scores, using only valid pairs for the same person, scale and comparable instrument. | p.p. | Higher is better; alone does not prove causation. | New collection: pre/post tests |
| N10 · Knowledge retention | Check what remains after training. | Average of later review − immediate post-test percentage scores, among valid pairs; fix the review interval. | p.p. | Higher is better for maintaining the level; negative change indicates observed loss. | New collection: later test |

### Time to first report: collection specification

Record campaign, stable person identifier, `delivered_at`, `reported_at`, source and observation closing time. Use timezone-aware timestamps on a common basis, preferably UTC, retaining the display timezone. The campaign date and a report Yes/No value **cannot establish minutes or hours**.

A valid report belongs to the campaign, has confirmed delivery and occurs after that person's delivery and before observation closure. Deduplicate reports per person/campaign. Exclude test records and automatic events under a documented validation rule. Calculate N01 once per campaign; N02 uses individual reporters. If the actual exposure start is unknown, N01 is Not measured.

If no report occurs by closure, record **No report observed in X hours**, with collection coverage; do not use zero or infinite duration. A report without a timestamp can confirm C09 but not N01 or N02. Do not impute times for non-reporters. Small audiences and staggered deliveries need additional context. N03 also requires first-interaction timing; reporters with confirmed absence of interaction through closure count in the numerator, while unknown sequences are excluded from the denominator.

### Departments above 50%: a verifiable definition

In this catalog, **affected** means a person with at least one simulated exposure event: click, QR scan, reply, attachment open, macro enablement or data submission. An email open or report alone does not count. It does not mean a victim of a real incident. If the program chooses a different event set, record a new version before comparing.

Within a campaign, use the department snapshot in the participation, not the current employee record. Deduplicate people within each department. A composite outcome is known if at least one exposure event is Yes, or **all applicable events** are confirmed No. Non-applicability requires an explicit scenario decision; an empty field means neither No nor Not applicable. Without any Yes and with an applicable event unknown, classify the composite as unknown.

N04's denominator is affected + known unaffected people with confirmed delivery. Coverage is that denominator ÷ unique people with confirmed delivery in the department. Publishing coverage prevents a few observations from appearing conclusive. To pool several campaigns, define one reference department per person and a transfer rule; do not directly add historical department groups.

**Fictional example:** Department A has 10 delivered people, 8 known outcomes and 5 affected people. N04 = 5/8 = 62.5%; coverage = 8/10 = 80%. It enters N05 **among observed people**, although 5/10 = 50% does not establish that more than half of everyone exposed was affected. Department B has 4/8 = 50% and does not enter. Department C has no known outcomes: Not measured, not zero. N05 = 1 department; N06 = 1/2 = 50% of assessable departments. Always disclose department C and unknowns too.

Define a minimum sample and acceptable coverage locally before using the threshold for decisions. To claim “more than 50% of the entire exposed audience,” require complete data or demonstrate confirmed affected ÷ all exposed > 50%; do not silently change denominators.

### Recurrence and knowledge

Fix a window, such as the quarter chosen by the company, without turning that example into a framework obligation. Count at most one occurrence per person/campaign. N07 uses N04's composite outcome; disclose people without two known observations. N08 requires confirmed No; Not measured is not recurrence. These numbers do not establish intent, negligence or sanctions.

N09 and N10 require a reviewed instrument, equivalent scales, valid pairs and missing-person counts. A pre-test of 40% and post-test of 70% represent **+30 p.p.**, not +30%. A post-test of 70% and later review of 60% represent −10 p.p. Comparing only paired respondents can introduce bias; report coverage and do not attribute every change to training.

## Minimum record for each selected indicator

| Field | What to record |
|---|---|
| Identification | ID, name, version, objective and intended decision. |
| Definition | Formula, unit, direction, numerator, denominator, deduplication and eligibility. |
| Collection | System/source, required fields, owner, frequency, timezone and cutoff date. |
| Context | Audience, reference department, scenario, period and observation window. |
| Quality | Positives, negatives, unknowns, coverage, sample size and limitations. |
| Local target | Baseline, justified target and approver; Contextual measures may not require a numeric target. |
| Follow-up | Previous/current result, decision, action, owner and next review date. |

## Example interpretation and decision

In a fictional campaign, the first report arrives 7 minutes after the first delivery, but only 2 of 50 people report. N01 is low; report rate and coverage remain necessary. Another campaign has a first report at 12 minutes and 30 reporters among 50 known outcomes. First-report time alone cannot identify which program is more effective.

Start with the four domains, overdue actions, clicks, reports, completion and coverage. Add reporting time, department concentration and recurrence when reliable data exist. Link each decision to diagnosis, action and the next measurement, considering disclosure of small groups and individual identities.

Continue with [review and next cycle](EN-PROGRAM-REVIEW.md) and [annual planning](EN-PROGRAM-PLANNING.md). This document does not modify existing formulas, databases, targets or installation records.
