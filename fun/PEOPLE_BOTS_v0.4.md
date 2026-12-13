# People Bots · Evolution 0.4
## The $10 rule

December 13, 2026 · LuCiDeMeRGeNCe · Human–AI design collaboration with LuCiD (ChatGPT)

[Current checkpoint and history](README.md) · [First board and economy](PEOPLE_BOTS_v0.3.md) · [Worked decision guide](experiments/market-guide.md)

**A citizen has $17. The legal limit is $10. By the time an officer arrives, she has $10. How much should the officer collect?**

Under the rule we chose to explore, **nothing**. The original balance gave the officer a reason to go. The balance at collection determines what the officer can take. Those two moments give citizens time to act.

This checkpoint extends [Evolution 0.3](PEOPLE_BOTS_v0.3.md). It records design decisions and a proposed dice model. The full enforcement system has yet to be implemented or playtested.

## What a player controls

The first board starts with forty citizens, basic homes and a community kitchen. The player can watch, pause, rewind, introduce a general rule and compare what happens. Neither the player nor an AI acting for the player can edit a balance, move an officer, rewrite a citizen’s scores or choose a die result. Society must carry out the rule.

**For the first release, every published rule becomes known immediately to every citizen and institution.** An officer never has to visit the kitchen to find out what law to enforce. Communication options can wait. Knowing a law says nothing about who is breaking it.

Start with a small library of configurable rule types. Show only the choices that matter for each type. A purchase limit needs a quantity. A financial rule that takes money also needs a destination. The player should see which capabilities are missing before expecting a rule to work.

| Setting | Choice for this example |
| --- | --- |
| Subject | Every citizen’s individual bank balance |
| Maximum | $10 |
| Discovery | Authorized account records reveal balances above the limit |
| Enforcement | A police officer must reach the citizen and complete collection |
| Amount | The portion of the current balance above $10 |
| Destination | Remove the amount actually collected from circulation |

This is a **balance cap**, distinct from the percentage levy illustrated in 0.3. The cap covers money in the account. A home or a share of a restaurant does not count toward this example’s limit. A treasury or redistribution could be alternative destinations in future configurations.

## One record system, three ways to learn

The first financial model gives each citizen one account holding all her money. A financial rule can authorize access to the relevant records. Proximity alone need not reveal anyone’s savings. Other rules can use the same small set of information sources.

| Source | What it supplies |
| --- | --- |
| Observation | Something an officer personally witnessed |
| Reporting | An allegation or lead from another citizen |
| Records | A fact the institution is authorized to read, such as a balance at a particular time |

Keep the event, what a citizen believes and what an institution knows separate. An account record can establish a balance at a given moment. A report of theft still needs assessment.

## From detection to collection

An authorized record flags a balance over $10. Police receive an assignment. Travel, competing assignments and staffing affect how long the response takes. Publishing a rule cannot create a police service. The original requirements for community support, funding and staffing still apply.

Consider three branches from the same moment. A has $17 and B has $6. Assume no other transactions or income payments occur during the example.

| Before the officer reaches A | A at collection | Collected from A | What follows |
| --- | ---: | ---: | --- |
| A keeps the money | $17 | $7 | A retains $10. The collected $7 leaves circulation. |
| A spends $4 | $13 | $3 | The seller receives $4. Only $3 leaves circulation. |
| A gives B $7 | $10 | $0 | B now has $13. That balance creates a separate $3 excess to investigate. |

A flag does not freeze funds or create a collectible debt. Once an officer secures contact with an unprotected citizen, the remaining excess is surrendered without a further refusal roll. How organized private protection affects collection is still open.

Keep the loophole visible. A player may welcome faster spending, dislike repeated transfers or discover that a policy encourages investment. Let the player decide whether to change the rule. Track the balance when flagged, time spent responding, balance when reached, amount collected and final destination. That record distinguishes a failed encounter from a successful visit where no excess remains.

## Three thieves, three different lives

Three citizens may be equally willing to steal. Two are caught repeatedly and spend much of their time in jail. The third repeatedly escapes and accumulates enough wealth to influence the town. These are possible histories. No one receives a permanent criminal designation.

**Willingness, ability and opportunity are separate.** Greed, honor, compassion, foresight, risk tolerance and sociability remain the six working tendencies. Relevant tendencies and circumstances shape choices. Occupational talents shape what someone can accomplish. A citizen inclined to steal may be terrible at evasion. An honest, dedicated officer may struggle to apprehend anyone.

The community’s most gifted potential officer might earn her living making gourmet sandwiches. Hiring her could improve enforcement while costing the town a remarkable cook.

### Proposed D20 encounter

This roll applies when an officer within range attempts to apprehend someone who is evading contact. It decides whether the officer catches up. It cannot establish guilt, impose a jail sentence or change the amount owed. A cooperative encounter needs no contest.

Use talent scores from 1 to 10 for this test. The officer rolls one fair twenty-sided die.

**Required roll = 11 + evasion talent − apprehension talent.** A roll equal to or above the requirement succeeds.

| Evasion | Apprehension | Required roll | Chance per encounter |
| ---: | ---: | ---: | ---: |
| 10 | 1 | 20 | 5% |
| 10 | 5 | 16 or higher | 25% |
| 10 | 10 | 11 or higher | 50% |
| 5 | 10 | 6 or higher | 75% |
| 1 | 10 | 2 or higher | 95% |

These are illustrative probabilities. An even match gives either side an equal chance. At the extremes there is still a chance of surprise. The earlier market guide rolls low for a behavioral choice. This contest rolls high for success. Display the comparison sign with the roll and test whether a single convention would make both easier to read.

**One roll per distinct encounter.** Standing within range for twenty simulation steps must never generate twenty automatic attempts. Even a 5% chance becomes about 64% across twenty independent attempts. Defining a new encounter matters as much as tuning talent.

## Let both sides learn

Try one simple pattern across occupations. Remember the circumstances and result of a choice, occasionally try another available action, and become more likely to repeat choices that worked. Keep the evidence local to the citizen. Fixed talent can coexist with better judgment gained through experience.

A citizen may learn that spending before collection changes the amount remaining. An officer may learn which assignments tend to expire uncollected. A cook may learn when customers will pay for a better meal. These are possibilities to test. Record the choice and outcome so the player can tell what changed. Do not script who eventually wins.

## Where to resume

**After a citizen escapes, can an officer try again that day if they meet again, or does the escape hold until tomorrow?**

Keep discussion on that decision before adding more mechanics. Test the answer with the same citizens and starting conditions. Watch whether a gifted evader can remain elusive, whether a gifted officer makes a difference and how much public time is spent pursuing one person. Leave the starting population’s random versus curated scores open.

[Return to the evolution record](README.md)
