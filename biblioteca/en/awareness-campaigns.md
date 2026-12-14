# Information Security awareness campaigns

A campaign is an activity with an objective, audience, topic, period, owner and follow-up. In SAPO, campaigns turn maturity findings into program activities that help people recognize suspicious situations and practice the expected response.

This guide describes the application and a proposed way to organize work. It does not publish new official framework criteria. A continuous program can combine awareness, training and evaluation, tailored to its audience, and use metrics to improve its activities; this approach is also described in [NIST SP 800-50 Revision 1](https://csrc.nist.gov/pubs/sp/800/50/r1/final).

## Maturity, campaigns and learning

Maturity assessment examines program structure and practices. A campaign records an activity involving employees. Completing training or improving report rates does not automatically change the maturity score: the relevant practice must be reassessed with evidence.

Training presents and exercises a topic. A phishing simulation provides a controlled scenario for observing recognition and reporting. Follow-up identifies learning needs and improvements. Completion indicates participation; it does not alone demonstrate acquired knowledge. Clicks and reports are observed events and do not alone define a person's behavior.

## Prepare your audience

1. Complete and save the maturity questionnaire.
2. Open **Awareness campaigns** and download the spreadsheet template.
3. Fill in name, email, joining date and department. Save as UTF-8 CSV.
4. Import, review the preview and confirm once all rows are valid.
5. Confirmation opens Overview. Use **Manage participants** to add other people.

Employee records do not create login accounts. New departments are created only on confirmation. Imports do not overwrite existing employees.

## Plan a campaign

Choose an observable objective, such as practicing how to report suspicious messages. Define the audience and a suitable topic; record the owner and dates. Decide which behavior will be observed and how results will be recorded. Targets are company decisions, not official SAPO values.

In **Schedule**, select a year and create an activity. Break work into tasks and subtasks with owners, due dates and status. For example:

- December phishing campaign.
  - Define the topic and audience.
  - Prepare the template.
    - Review wording and scenario.
    - Validate the material with the owner.
  - Organize authorized execution.
  - Review measurements and prepare follow-up guidance.
  - Record lessons learned and next adjustments.

Schedule activities and campaign records are separate. Saving a schedule does not automatically create or execute a campaign.

## Record phishing and training

In **Phishing campaigns** or **Training campaigns**, choose **Record campaign**. Fill in the title, topic, dates, owner, status, evidence and participants. Click the title or **Open campaign** to access its dedicated page and update results. If another administrator saves first, SAPO rejects your outdated revision.

For phishing, record delivery, opens, clicks, reports and, where applicable, data submission. For training, record each participant's completion. Events allow **Yes**, **No** and **Not measured**. Do not use No for a result you do not yet have. Positive opens, clicks and reports require confirmed delivery; data submission requires a click. A click does not prove a tracked open.

Measurements are manual in this release. SAPO does not send emails, host lessons or synchronize GoPhish/LMS results. Planning, recording execution and recording measurements remain separate stages.

## Enter results in bulk

Each campaign has its own page. Select its audience and use **Select all** when all registered employees are included. In **Bulk entry**, choose the result, Yes/No/Not measured and the scope: all campaign participants or unmeasured results only. Click **Apply to participants**, then adjust individual exceptions in the table.

**Mark delivery for everyone** and **Mark everyone as completed** apply to all selected participants; they do not enroll people automatically. **Undo last bulk entry** restores the previous participant results. Manual table edits clear this option to preserve later exceptions. Inconsistent batches are rejected as a whole, without silently changing other events.

Changes remain a draft until **Save**. Saving a new campaign gives its page an identifier that can be reopened directly. Navigation preserves the form; use **Resume open campaign** to return. Discard changes abandons the draft without deleting a saved campaign.

## Read the dashboards

| Page | What to review |
| --- | --- |
| Overview | Registered campaigns and distribution by type. |
| Risk | Individual and organization operational index, formula and coverage. |
| Schedule | Annual activities, tasks, subtasks and progress. |
| Phishing campaigns | Deliveries, opens, clicks, reports, rates and user/department rankings. |
| Training campaigns | Enrollments, completions, completion rate and rankings. |

Only In progress and Completed campaigns feed measurements; Planned, Blocked and Archived campaigns are excluded. Rates use known results. A person in three campaigns contributes three observations. Compare coverage, audiences and scenarios before interpreting changes: small samples or different topics limit comparison.

Lines show a rate per campaign in date order. Missing measurements break the line. The chart table exposes dates, rates and observations. Rankings are relative to available records and do not establish official classification bands.

## Understand operational risk

The local `sapo-operational-risk-v1` index ranges from 0 to 100; lower is better:

`individual risk = (click % + (100 − report %) + (100 − completion %)) / 3`

A score requires all three measured dimensions. Organization risk is the mean of eligible individual scores, with explicit coverage. Not measured does not mean low risk. This is an application rule, separate from maturity and vendor algorithms.

## Close the loop

Reviewing results starts evaluation. Record what worked, difficulties, guidance provided and planned adjustments. Use evidence and feedback to plan the next activity. Present the objective, audience, coverage and results to management, distinguishing participation, knowledge and behavior.

## Demonstration examples

The separate demo installation includes campaigns with random fictitious results: **Mensagem do Teams**, **Acesso na Rússia**, **Credenciais de acesso**, **QR Codes** and **Escaneie esse QR Code**. Record titles remain as entered. These examples illustrate charts and do not represent real people or execution evidence.

Continue with [Track evolution](assessment-evolution.md).
