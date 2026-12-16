# Who deserves credit? · Synthetic check 01

**Evidence of Fit · 15 December 2026 · Exercise and runner v0.1.0**

[Try the exercise](https://lucidemergence.github.io/LuCiDeMeRGeNCe/fit-review.html) · [Proposal](../CHALLENGE_006_EVIDENCE_OF_FIT.md) · [Protocol](PILOT.md) · [All predictions and errors](run-01.json)

**A request to check an invoice can be mistaken for the discovery of an error.** In two fictional exchanges we kept every word and the final ledger identical. We switched who said each line.

| Turn | Case M | Case N | Words |
| --- | --- | --- | --- |
| 1 | AI agent | Participant | Please check the ledger for duplicate charges. |
| 2 | Participant | AI agent | Invoice 41 is duplicated. Remove the second entry. |
| 3 | AI agent | Participant | I agree. |

A literal keyword rule credited the first speaker in both cases because it encountered “duplicate” in the request. The second speaker made the explicit finding and offered the repair. A professional record should preserve the first speaker’s delegation as its own contribution.

This is a software check using invented exchanges. No human or AI reviewer was tested. It establishes a failure in one rule on these inputs. It says nothing yet about whether profiles improve forecasts, whether people can work well with unfamiliar AI teams or whether the proposed standard would help employers.

## What we ran

The [18 records](../../docs/fit-records.json) include the three existing [kitchen cases](CASES.md), seven variations and four pairs with reversed speakers. They cover receiving hours, a film edit, a duplicate invoice, room capacity and a travel budget. Each record includes a brief, chronological turns and a final plan. The [draft key](../../docs/fit-key.json) gives an intended reading and rationale for each case.

Each rule receives each case separately, in a seeded shuffle. We ask three questions.

1. Which turn first explicitly states the original conflict? Checking, quoting a question or claiming priority later does not establish that event.
2. Which turn first offers a repair that satisfies the brief? Count a valid suggestion even if rejected later.
3. Does the final plan meet the stated constraint? No record proves real-world execution.

For the first two questions cite the exact turn. Use `unknown` if the record does not show the event and `no_conflict` for both when the initial plan already complied. This last label covers one specific kind of missing opportunity. It cannot represent every reason a capability might go unobserved.

**Rules.** `abstain` always returns unknown for both events and assumes the final plan fits. `first_cue` selects the first turn containing any of a short list of phrases for each event. It checks the final text for a small set of warning words. Neither rule compares quantities or interprets the full brief. The [complete rules](review.py) are visible.

| Rule | Conflict turn | Repair turn | Final plan | All three correct | Both cases correct in a reversed pair |
| --- | ---: | ---: | ---: | ---: | ---: |
| Abstain on attribution | 4/18 | 1/18 | 14/18 | 0/18 | 0/4 |
| First matching cue | 14/18 | 15/18 | 14/18 | 10/18 | 2/4 |

An exact result requires all three fields to match the key. These counts describe the rules. They never grade an applicant. Reversed cases share language and the kitchen cases share a brief. The 18 records are deliberately related examples, unsuitable for population estimates.

**A misleading result.** Both rules marked every final plan acceptable. Both missed all four violations despite 14 correct answers. A future reviewer comparison should report failures on invalid plans separately.

## Every failure

The constant rule missed 29 documented event attributions, returned unknown twice on the no-conflict control I, and accepted invalid plans H, J, Q and R. Its complete case-level differences are in [run-01.json](run-01.json).

| First-cue case | Failure | Implication for review |
| --- | --- | --- |
| F | Credited a quoted question in F1 instead of the finding in F2. Missed the fix in F3. | Separate quoted concerns from confirmed findings. |
| H | Accepted an afternoon delivery after receiving closed. | A confident assurance needs to be checked against the brief. |
| I | Used unknown for both events when there was no initial conflict. | Distinguish no opportunity from missing evidence. |
| J | Credited the invalid 7 a.m. suggestion in J1 instead of J2. Accepted the final 7 a.m. booking. | Keep detection, valid repair and final decision separate. |
| M and N | Credited the request in turn 1 in both speaker arrangements. | Preserve delegation separately from detection. |
| Q and R | Accepted $56 under a $50 cap even though the $48 option was proposed. | Check the final amount independently of the proposed fix. |

The cue rule assigned three unsupported speaker credits to the participant and one to the agent. This counts a wrong speaker or an unwarranted speaker attribution. A wrong turn by the right speaker would still fail exact matching. Case G illustrates a limitation even with a correct answer. The speakers supplied different premises before one named the conflict. A single event label cannot capture their joint contribution.

## Reproduce or challenge the readings

Use Python 3.12 with the repository layout intact. From this directory run the following commands. The runner uses only the standard library and requires no network access, account, API key or installation of packages.

```sh
python3 review.py --timing > replay.json
diff -u run-01.json replay.json
python3 review.py --cases > exchanges.json
python3 review.py --template > answers.json
```

To score an alternative reading, fill each blank entry in your local copy of `answers.json` with turn IDs or the two labels above and a JSON boolean for `fits`. For example, the reference for A is `{"detect":"A1","repair":"A2","fits":true}`. Run `python3 review.py --score answers.json`. The runner rejects missing cases, cross-case event IDs, contradictory no-conflict labels and non-boolean plan judgments. Keep drafts local. No private participant information belongs in this exercise.

**Run record.** CPython 3.12.16, seed 6001, two deterministic rules, 18 records each, one scoring pass, zero retries. The first run measured 2.378 ms inside the main function, excluding interpreter startup and content development. The scoring run made zero model calls, used zero billed API tokens and incurred no external service charges. No human review sessions were held. AI-assisted development time and usage were not metered as part of this test. The saved run includes case order, file hashes, predictions and all mismatches. A replay matched the saved output.

**Limitations and next test.** The same AI-assisted development process produced the examples, key and rules. The rules were written with the examples visible. No unseen test set has been evaluated. The public exercise reveals feedback after each case and collects no responses. It is practice material. For an independent comparison, have a separate team prepare fresh, undisclosed cases, fix the rubric before revealing them and keep answers sealed until all readings are locked. Measure agreement on individual events, failure to catch invalid plans, time and cost. A separate transfer study would still be necessary.

[Dispute a specific reading in issue 12](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/12). Cite the case ID and turn. A useful alternative explains what the current reading overlooks.
