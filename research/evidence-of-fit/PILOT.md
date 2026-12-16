# Evidence of fit · Pilot protocol v0.1

[Challenge 006](../CHALLENGE_006_EVIDENCE_OF_FIT.md) · [Paired attribution test](CASES.md) · [Review](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/12)

**Design for review · 15 December 2026.** No data have been collected. The numerical choices below are starting points for criticism. Before recruiting anyone, freeze the tasks, answer keys, models, analysis, exclusions, practical effect thresholds and stopping rules in a dated registration. A feasibility exercise cannot validate a credential.

## First test the measurement

Use the [fictional comparison cases](CASES.md) to check whether a reviewer can distinguish finding a conflict from approving a repair. Test the cases separately and in shuffled order. Keep an untouched set of variants for later evaluation. Include cases with no chance to demonstrate the behaviour, cases where delegation is the right action and cases where a verbose explanation hides an error.

Start with existing models and explicit instructions. Record usage, latency, retries, tool charges and human review time. Model training is outside the initial design. A mathematical transformation cannot recover evidence a transcript never contained.

## The proposed record

Five task teams assist the participant in five sessions. A final review team creates a sixth record explaining its reconciliation. Retain the five authorized session transcripts and the review transcript separately. The sixth is an interpretation of the other five. Counting it as a sixth independent observation would inflate confidence.

- **Before work**, agree on the brief, constraints, available resources, accommodations, allowed tools, private information boundaries and acceptance test. Log task choice and prior familiarity separately.
- **During work**, agents genuinely help. Preserve time-ordered, visible proposals, actions, corrections, artifacts and tool results with speaker and version identifiers. Record which evidence an agent saw. Never request private model reasoning. Keep assessment instructions and audit records outside participant control. Rotate model configurations on a balanced schedule and reset context between people.
- **After work**, each team cites events for its observations before seeing other teams' judgments. A separate reviewer checks the original evidence. Have human raters work independently before reconciliation. Hide identities, model brands, prior ratings and outcomes where feasible. Keep speaker roles visible for attribution. Grade finished work separately with condition labels removed.
- **At reconciliation**, retain disagreement, alternative explanations and source references. Five agents sharing a model can repeat one mistake. Compare their ratings with blinded humans, report agreement and errors by model family, and rerun the analysis leaving each family out. Do not interpret a majority vote as ground truth.

For each capability record the opportunity, actor, action, evidence reference, observed consequence, counterevidence, constraints, reviewer uncertainty and scope. Use *observed*, *contrary evidence*, *unclear* or *no opportunity*. Record distinct events separately. Never collapse the last two states into a low score.

## Does the profile add useful information?

**Primary feasibility test.** Use constructed tasks with known constraints. In the pilot, vary the first four projects and reserve a matched fifth task for transfer. Use a fresh assistant configuration on task five. Rotate task variants and model order across participants. The unrestricted five-project portfolio remains the proposed everyday format. Its usefulness must be tested separately.

1. Define a specific outcome in advance. For example, a revised delivery plan must satisfy every stated time and capacity constraint, checked against a withheld key. Record failure, unresolved ambiguity and noncompletion separately.
2. Freeze two forecasts before revealing task five. One panel sees only the first four final products and briefs. The other sees those plus the event-based profile. Give both the same description of the fifth task, time limit and model capabilities. Randomize panel assignments across people and keep the two forecasts for each person independent. No panel sees the fifth interaction or its answer key.
3. Each panel predicts a probability of success. Compute the squared difference between each forecast and the binary outcome. Average the paired differences in loss, portfolio alone minus portfolio plus profile. Positive values favour the profile. Report the interval from resampling participants, completion rates, missing outcomes and best- and worst-case sensitivity. Never treat multiple agent ratings as extra participants.
4. Compare with an equally short factual summary of the work and a cheap checklist. If a simpler method performs as well at lower burden, prefer it. Freeze the minimum useful improvement before the trial. An interval spanning both useful benefit and harm is inconclusive. An upper bound below the minimum useful improvement argues against adoption for that setting.

A final five-task profile may be created only after forecasts are locked and outcomes recorded. A laboratory task cannot establish workplace performance. That would require new, consented follow-up with relevant outcomes and independent replication.

## Did the partnership add value?

On a separate controlled subset, use three equivalent variants per problem. Randomly counterbalance variant and order across person alone, AI alone and person with AI. Keep information, time windows and allowed resources comparable. Match AI model, tool access and compute allowance across AI conditions. Log human time and total cost in all arms. Give each condition a fresh problem instance to reduce rehearsal.

Score with a common blind rubric. Report the paired difference against **each** solo condition, with uncertainty, errors and resource use. Require a predeclared useful advantage over both before claiming complementary performance. Check whether a cheaper solo approach wins on cost or risk. Self-selected projects without credible comparisons support descriptions only.

## Where the method can fail

| Threat | Check or action |
| --- | --- |
| A better agent makes a participant appear more capable | Swap model strength and repeat with matched budgets. Report configuration-specific effects. |
| Reviewers favour fluency, verbosity or familiar language | Rewrite the same decision in different styles. Preserve meaning and test whether credit changes. |
| A task never allows a particular behaviour | Log opportunities. Offer comparable accessible alternatives and preserve unknowns. |
| Successful applicants alone finish the assessment | Report everyone who started, reasons for withdrawal when volunteered and sensitivity to missing data. |
| The assessment changes behaviour or burdens recipients | Compare observed and unscored work where consent permits. Allow withdrawal and stop the affected activity on harm. |
| A complex matching model discovers accidental patterns | Compare simple rules against any tensor model across capability, task, team and context. Use unseen people and task families. Drop extra complexity if it does not generalize. |

Do not derive protected traits from transcripts. Any fairness audit involving sensitive information needs a separate purpose, consent, safeguards and adequate sample sizes. Publish uncertainty and unresolved disparities. Avoid generalizing from a convenience sample.

## Privacy and authority

Start offline with fictional records. Before a human trial, obtain appropriate ethics, privacy and security review. Define who can inspect each data type, where it goes, retention periods, deletion procedures, incident response and a human appeal process. Give participants a plain-language preview, correction rights and control over each release. Separate identifiers from evidence and restrict raw records to the authorized study team. Do not publish raw transcripts, private task materials or participant profiles in this repository.

Use equal resource allowances in comparisons. If participants ever cover their own compute costs, provide a funded alternative for anyone unable to pay and test for access effects. No participant may purchase extra influence over an assessment. No agent may contact a recipient, raise funds, commit money or act on a person's behalf merely because a task mentions it.

## Who would pay?

We distinguish three costs.

- **Developing and testing the method.** A possible one-time campaign could cover the remaining cost of a prototype and pre-commercial trials after accounting for work and resources already contributed. A pilot budget would include trial participants’ compute. We would not charge them again for the same use.
- **Using the standard.** The specification would be free. Lucid Emergence would collect no certification fee, royalty or margin.
- **Running an assessment later.** The preferred model is direct payment by the applicant to the providers for actual use. Log usage and itemize any other necessary costs separately. Show an estimate and cap before starting. Preserve equal allowances, an alternative for people unable to pay and separation between payment and scoring. Direct billing must not expose private records or give applicants control over evaluator instructions or logs. The funding source for subsidized runs and a workable billing design remain open.

[Funding and stewardship](../CHALLENGE_006_EVIDENCE_OF_FIT.md#a-free-standard-that-others-can-carry-forward) · [Support policy](../../SUPPORT.md)

## What would a feasibility study consume?

An illustrative, independently operated pilot with 100 people and five tasks each would produce 500 task sessions and 100 review records. This is an arithmetic example, not a determination of sample size. Size a later study from measured variability, attrition and the minimum useful effect.

| Resource | Planning assumption | Estimated use |
| --- | --- | ---: |
| Participant time | 100 × C$100 allowance | C$10,000 |
| Human review of selected evidence | 100 × 2 reviewers × 0.5 hours × C$50/hour | C$5,000 |
| Development and operation | Fixed allowance | C$8,000 |
| Independent methods, privacy and security advice | Fixed allowance | C$5,000 |
| Hosting and tools | Fixed allowance | C$1,000 |
| Text inference | 100 × (1M input × US$2/M + 0.2M output × US$10/M) × 1.40 CAD/USD | C$560 |
| **Illustrative total** | **Before tax, reserves or extended validation** | **C$29,560** |

The assumed [text rates](https://openai.com/api/) and exchange rate are replaceable inputs. Include repeated context, independent comparisons, review and billed reasoning in actual usage. Ten times the token volume would raise inference to C$5,600. Full transcript review, extra forecasting panels, accessibility support, tool calls and additional trials may materially increase costs. Check actual participant burden and fair compensation before budgeting. The C$29,560 example covers an entire hypothetical pilot. Only C$560 models text use in that scenario, or C$5.60 per person. Neither amount determines an applicant charge or a campaign target. Before any campaign, subtract confirmed contributions, identify the remaining work and publish a budget that accounts for fees and contingencies.

## Release sequence

1. Publish this specification and invite counterexamples.
2. Run synthetic attribution tests and report every failure along with costs and versions.
3. If the method warrants it, register a small supervised feasibility study after review. Publish aggregate results, including null and harmful outcomes.
4. Decide whether a larger independent study is justified. Keep role matching exploratory until those claims have their own evidence.

A later amendment should record what changed, why and whether anyone had already seen relevant outcomes.
