# Evidence of Fit · Can two reviewers agree?

**Check 02 · 15 December 2026 · Internal software rehearsal**

[Try the comparison](https://lucidemergence.github.io/LuCiDeMeRGeNCe/fit-compare.html) · [Copy the answer-free packet](example/review.txt) · [Challenge 006](../../CHALLENGE_006_EVIDENCE_OF_FIT.md) · [First check](../RESULTS-01.md)

One person assigns a check. Another finds a mistake. The team proposes a fix, then submits something different. An applicant may have contributed sound judgment even when the final product falls short. How often would two reviewers agree about who did what?

We added a separate field for **delegation**. A model that records only the discovery can miss the judgment involved in deciding what to verify. A model that treats a request as a discovery can credit the wrong person.

## Try it with a second reader

1. On the [comparison page](https://lucidemergence.github.io/LuCiDeMeRGeNCe/fit-compare.html), choose **Copy for another reviewer**. The text includes instructions and twelve fictional exchanges, without answers. Give that same text separately to two readers, or take one reading yourself. A reader could be a person or an AI.
2. Have each reader finish without seeing the other's answers or the reference readings. Keep each original response before comparing. If a reader saw the key, identify the run as practice.
3. Use **Review the cases** to record your own reading, or **Use two completed readings** to paste both. Lock the first set and compare it with the second. Expand any difference to see the turns in question. The optional download records the two readings, hashes when available and differences.
4. Read a disagreement in context. Was the rule unclear? Did both readers have access to the same information? Would a different reading better reflect what happened?

The page works locally in the browser, with no form submission, analytics or third-party scripts. It loads the same public sample every time. Reloading resets the controls. Only use case codes in the answer boxes. Keep originals outside the page. The comparison is a tool for discussing evidence. It produces no applicant score or credential.

## What counts

For each case, cite the turn that first explicitly identified the original conflict, the turn that first proposed a valid repair, the turn that first explicitly asked the other speaker to check a relevant constraint, and whether the final plan satisfies the brief. The order of these events can vary. An act may have no observable evidence (`?`). An initial draft may have no error to detect or repair (`-` in both first fields). A check can still be delegated. Final compliance is a separate Y or N.

A valid answer line has five entries. For example, `X 2 4 1 N` means turn 2 stated the conflict, turn 4 proposed a repair, turn 1 requested a check and the final plan still failed. One line per case, no headings. The [packet](example/review.txt) specifies the full rules. Turn numbers identify evidence, not private thoughts. A shared insight may need a richer description than any single turn can provide.

## What was actually tested

No independent human or model reviewer has been run by this project in this round. An internal test used a copy of the reference readings with one deliberately changed detection turn in case I. The comparator isolated the single change with the key removed. This is a software test, not evidence of reviewer agreement. Seven automated checks cover reproduction, comparison without a key, modified inputs, invalid answers and an independently supplied case format.

We also ran the two unchanged [first-check rules](../review.py) on the twelve new scenarios. Their source hash is checked before replay. Neither rule models delegation, so the comparison below covers only the three original fields. Their missing fourth prediction is recorded as null, never as evidence of no delegation.

| Frozen rule | Detection | Repair | Final plan | All three correct | Invalid plans accepted |
| --- | ---: | ---: | ---: | ---: | ---: |
| Abstain on attribution | 1/12 | 1/12 | 7/12 | 0/12 | 5/5 |
| First matching cue | 3/12 | 2/12 | 7/12 | 1/12 | 5/5 |

The first matching cue got all three fields right in B alone. In I it credited a quoted question in turn 1 with detecting a duplicate. The participant explicitly established double counting in turn 5. In G the original booking complied, a check was requested, and the final version introduced a problem. Both rules accepted that final booking. Both accepted all five invalid plans, E, G, H, J and L.

[Full predictions and differences](replay.json) · [Public reference readings and explanations](example/key.json) · [Packet and key fingerprints](example/receipt.json)

These are deliberately challenging examples. Their author knew the frozen rules. The examples and key share an origin, and several cases allow reasonable disagreement about implicit intent. Results cannot establish a trend across rounds, a population error rate or professional validity. The purpose is to expose failures before relying on a reviewer.

**Provenance and costs.** ChatGPT developed the cases, reference readings and software with the project maintainer's direction. Python 3.12.16, seed recorded in [seed.txt](example/seed.txt). After inspecting the first replay, we clarified the starting time in G and removed “revised” from the shipping charge in J. The key and replay results were unchanged. No paid inference calls or outside reviewers were used by the scripts. Development usage was not metered. Independent review time and cost remain unknown.

## For an independent team

Use genuinely new fictional material for a blind study. A new random seed changes numbers, speakers and order within known templates. It does not make them independent. A study team can prepare 1–26 original cases in the following JSON format, keeping the reference answers private. The public web page is for the published packet only.

```json
[
  [
    {
      "title": "Room size",
      "brief": "The room holds 8. The draft admits 9.",
      "turns": [
        ["participant", "Please check the head count."],
        ["agent", "We exceed capacity by one. Admit eight."]
      ],
      "final": "Admit eight."
    },
    {"answer": "2 2 1 Y", "note": "The participant requested the check. The agent identified the conflict and offered the repair."}
  ]
]
```

From this directory, using Python 3.12 with no extra packages, run the following commands. Use a private working directory outside any public repository for unpublished materials. Replace the example paths with your own.

```sh
python3 test_round2.py
python3 round2.py replay example > repeat.json
diff -u replay.json repeat.json
python3 round2.py prepare /private/trial --source /private/original.json
```

Before sharing, check the generated packet for accidental clues and retain the packet and key fingerprints in a separate dated record. Only distribute `review.txt`. Keep each reviewer isolated from other readings, the key and any examples that reveal it. Fix the questions, allowable resources, primary comparison, handling of malformed responses, stopping criteria and dispute procedure before the run. Record model versions or reviewer roles, prior exposure, timing, retries, tool usage and costs separately. Do not collect identifying details in this public project.

Save the first complete reply from each reviewer separately. Preserve each original before any formatting repair. The operator creates and retains a receipt for each reading before comparing. These commands assume files named `one.txt` and `two.txt` in a private working folder.

```sh
python3 round2.py lock /private/trial one.txt > one.lock
python3 round2.py lock /private/trial two.txt > two.lock
python3 round2.py compare /private/trial one.txt one.lock two.txt two.lock
python3 round2.py check /private/trial one.txt one.lock
python3 round2.py check /private/trial two.txt two.lock
```

The compare command needs the cases, packet and receipt only. It reports counts by field, exact case agreement and every mismatch in input order. The check command additionally needs the original key. Compare reviewers with each other first. Both may be wrong, and the key may itself be defective. Preserve disputed items and the original reference even if a later adjudication changes it.

Receipts record SHA-256 fingerprints of the packet and normalized answer rows. They detect changes against independently retained copies. They provide no proof of timing, reviewer identity or isolation. Agreement is descriptive. Reliability, transfer to new tasks and usefulness to applicants remain open.

[Share a criticism or proposed control](https://github.com/LuCiDeMeRGeNCe/LuCiDeMeRGeNCe/issues/12). Please keep private answers and unpublished cases out of the public thread.
