# People Bots · Evolution 0.2
## Work, choice and satisfaction

December 13, 2026 · LuCiDeMeRGeNCe · Human–AI design collaboration with LuCiD (ChatGPT)

[Current checkpoint and history](README.md) · [Original brief](PEOPLE_BOTS_v0.1.md) · [Experiment 01](experiments/README.md)

**Where we paused** — Should a citizen who chooses never to work be able to sustain contentment through careful management of basic income? Leave room for different answers. This choice will influence prices, the value of leisure and why citizens take jobs.

**Status** — The society described here is in design. Only the earlier food-access experiment has run. This document is self-contained so someone joining the project can continue without the original conversation.

## The game in one scene

Mara can make excellent food. Elise wants to improve her home. Nora prefers a quiet afternoon and an occasional concert. All three wake up in basic shelters with enough daily income to cover necessities and save something. Nobody wakes up with a guaranteed dinner.

Mara has to guess how much to make before she knows what the others will buy. Elise might earn extra by working, then spend part of it on a treat because she is exhausted. Nora might be the only person with time to notice a neighbor has missed two meals. If everyone expects somebody else to cook, who eats?

These are possible choices. No occupation, personality or outcome is assigned to these three characters. Use three people to make the transactions intelligible. Use forty to discover patterns the example cannot anticipate.

## What changed since 0.1

| Earlier starting point | Current direction | Why it matters |
| --- | --- | --- |
| Food appears at a fixed site | Citizens produce food. Everyone receives basic income | Purchasing power, actual supply and timely access can diverge |
| One resource and no currency | Food, luxuries and art or culture, each with three quality levels | Citizens can earn, save, splurge and specialize |
| The first budget example spent all daily income on food | Basic survival should consume about half of daily basic income | Saving and discretionary spending become possible without a job |
| Forty people as the immediate design unit | Reason through three, then return to forty | A missing customer, impossible trip or unpaid service is easier to see |
| Player introduces institutions | Community support can establish policing. Private groups may organize independently | Authority, funding, participation and actual performance can differ |

The original ambition remains. Observe the citizens before intervening. Introduce rules, rewind, branch and compare histories. A player may discover that fewer rules work better or that an expensive institution earns its keep. Keep either conclusion possible.

## Design commitments

### A day has a cost

Everyone begins with a basic dwelling, local line of sight and no general communications network. A distant food producer can have unsold stock while someone with money goes hungry. Learning where goods are, preparing to obtain them and completing the journey are separate accomplishments.

**Time, attention and recovery constrain work.** A citizen occupied elsewhere cannot simultaneously look after everything at home. Work may expose possessions to theft, create fatigue and increase the appeal of comfort or an occasional indulgence. A job can accelerate a long saving plan while making that plan harder to follow.

Keep physical needs, cash, possessions and satisfaction distinct. A citizen may be healthy, solvent and dissatisfied at the same time.

### The economy

| Choice | Intended consequence | Still to determine |
| --- | --- | --- |
| Food | Three quality levels. Adequate quantity sustains health. Better preparation can bring pleasure | Recipes, production costs, shelf life, prices and whether variety matters |
| Luxuries | Three levels of discretionary enjoyment. A citizen can save for a rare indulgence | What one purchase provides and how long its effect lasts |
| Art and culture | Three levels of cultural experience and a livelihood for creators | Whether one creation can serve several people and how creators get paid |
| Shelter | A basic home for everyone and a path to lasting upgrades | Upgrade costs, who supplies them, maintenance and recovery benefits |
| Work or leisure | Earnings and faster progress compete with free time, attention and rest | How jobs form, who pays and how long a shift lasts |

Shelter is a durable possession. The three proposed production categories are food, luxury and culture. A separate building trade and paid connectivity remain possibilities.

In the proposed game scale, roughly **½ food per day** supports health for a typical citizen. Sustained shortfalls may cause frailty. Eating up to a full unit, individual variation and possible long-term effects of excess remain exploratory. These are fictional units. Keep the effects of quantity and quality independently visible.

**Budget check.** With two credits of basic income and a total basic daily cost of one credit, a citizen can save one credit on a day when necessities are available. That example expresses the target ratio. Exact prices, housing expenses and funding remain open. Do not carry forward the earlier one-credit income paired with a one-credit basic meal.

A producer spends effort before knowing demand. Unsold goods can waste work. Too little production loses potential sales. Record unfilled requests separately from demand the producer could never observe. Distinguish the cost of making a meal from the price someone pays for it.

Track who issues new money, who pays whom and where money accumulates or leaves circulation. A purchase transfers existing money. Issuing daily income adds money unless another account funds it. Check whether jobs have real customers and whether accumulated balances eventually make prices meaningless.

### What makes a life satisfying?

Basic food and basic shelter alone should feel unsatisfactory even when survival is secure. A middle mix of food, luxury and culture should generally support satisfaction. Above that, **delight** is a candidate name for the pleasurable range. The boundaries and aggregation rule are open.

A citizen might save for a dwelling, spend on one splendid evening or value an unhurried day. Test whether a short pleasure and sustained contentment need different time windows. Keep a citizen’s experience separate from the player's evaluation of society. A high average can conceal one persistently deprived person.

### Ability and motivation

Roll individual tendencies at population creation. Preserve striking combinations and occasional outliers. Compare ordinary seeded populations with explicitly unusual scenarios. Record sampling decisions, including any rejected draws. The distributions represent modeling choices.

**Talent** is occupation-specific and initially fixed. Talent may limit attainable quality, reduce production time or both. An unusually gifted cook could dominate a market because others find her food worth buying. Training and skill growth belong to a later version.

The following is a **candidate** set of eight tendencies. A 0–10 scale is convenient for inspection. Retain a trait only if it changes a meaningful decision.

| Tendency | Decision it might affect |
| --- | --- |
| Foresight | When to leave, how much to reserve and whether to save |
| Acquisitiveness or greed | How much surplus, status or luxury to pursue |
| Compassion | Whether to notice, investigate or respond to need |
| Integrity | Whether to honor a promise or respect another’s claim |
| Sociability | Whether to approach someone or share information |
| Risk tolerance | Whether to accept an uncertain outcome |
| Assertiveness | Whether to press a contested claim |
| Adaptability | How readily to change a plan after experience |

A desire for more can motivate saving, enterprise, indulgence or theft. A citizen with high integrity may still break a promise. A citizen who accumulates wealth may also give generously. Test combinations before adding a separate appetite for luxury. Avoid moral classes and automatic conduct.

## Proposed engine

### One clock, local knowledge

The simulation owns the clock. Playback speed changes how quickly the player watches. A first implementation can borrow the experiment’s 30-minute turns. Keep the timing and order public.

1. Apply scheduled changes, including income and any completed work.
2. Give each citizen the observations available from that position. Update memories with source, time and uncertainty.
3. Let each citizen continue a short plan or reconsider it when circumstances change. Record feasible alternatives and the cost of continuing.
4. Collect intentions before resolving contested goods. Use an explicit tie rule. A fixed order by citizen ID can create accidental privilege.
5. Settle movement, work, transfers, consumption and recovery. Balance goods and money against their recorded sources and uses.
6. Record outcomes, including plans abandoned before arrival. Learn from consequences and advance the clock.

Start with a small action vocabulary. Move, explore, observe, acquire, consume, store, communicate, request, give, take without consent, check on someone and wait. A welfare visit can combine memory, movement and conversation. Production and paid exchange need explicit costs and settlement. Avoid adding a new primitive for every story.

Distinguish **world facts**, **individual beliefs** and **institutional knowledge**. An individual can remember a location without knowing its hours. A report may be stale. A player or research AI may inspect a full history, while a governing AI should act on information its institutions actually possess.

### Chance without repeated pressure

A proposed experiment gives each citizen one daily roll of a twenty-sided die. This limits the multiplication of opportunities when time is split into smaller turns. A 10% independent chance repeated 32 times becomes about a 96.6% chance of at least one occurrence.

One shared roll could also make unrelated choices move together. Compare it with one draw per meaningful opportunity, such as the first encounter with a particular neighbor that day. Define when a new opportunity begins. Log the trigger, threshold, draw and result. Vary turn length to check whether the behavior changes accidentally. The dice rule is open.

### How someone goes looking for Elise

Yesterday Elise said she was low on food. Today Mara misses her at their usual meeting place. That absence can justify concern. It gives Mara no certainty about Elise’s condition.

Mara must first notice, then decide whether to investigate, travel, discover what happened and decide whether she can help. Assistance can arrive late. Elise may already be fine. A person with no regular contacts may quietly go hungry even among compassionate neighbors. Compare responding to requests with unsolicited visits. Measure who remains unseen as well as how many gifts change hands.

### What players can inspect

A selected citizen should reveal the current objective, evidence, alternatives, relevant tendencies, costs, chance and outcome. A short explanation should expand to the recorded calculation and underlying events. Preserve the reason at decision time. An AI can summarize it later.

For each version, disclose omissions such as deception, family obligations, relocation, illness, training or concealment of resources. If the model cannot represent hidden stocks, say so when interpreting an apparent success in controlling hoarding.

## Institutions the design must leave room for

Citizens can help, hoard, steal, cooperate or tolerate disorder. Track possession, personal claims, social recognition and enforceable ownership separately where those distinctions matter. A transfer can be visible while its legitimacy is disputed.

The community can opt into public policing when support reaches a threshold. A vote still needs staffing, compensation, time, funding and a way to handle disputes. Officers come from the existing population and retain their tendencies. Public service removes time from other work. Taxes, contributions, reputation and voluntary service are candidate mechanisms.

Wealthy citizens, including people who accumulated goods dishonestly, may hire private protectors. Rival groups can claim influence over areas, coexist or reach a stalemate. Keep the focus on social organization, access, competing obligations and legitimacy. Combat is outside the design.

A rule has a life cycle. Who heard it, understood it, chose to comply, reported a breach or had authority to act? Measure implementation costs, comprehension and conflicts alongside outcomes. The number of written rules alone tells us little.

## What has actually run

[The Missing Dinner](experiments/README.md) used forty citizens, a fixed daily food delivery and no currency. Across 100 matched seeds with directions enabled, an average of 36.61 citizens knew the location by the end of day one. Only 15.28 ate. In seed 17, Citizen 15 repeatedly missed dinner because her plan left twenty turns for a trip requiring twenty-one. The original learning rule never received the failure signal it expected.

The lesson for this design is to record why a plan failed even when a citizen never reached the destination. The experiment provides no evidence yet about income, production, satisfaction, theft, policing or actual human societies.

## Continuing the work

**Design method.** Consider the full set of interactions, then look for a smaller rule set that preserves the interesting choices. Test removing each mechanism. A good first playable version should let a player follow one consequential decision from motive to outcome and replay a different choice. The first playable subset remains open.

**Suggested next test.** Follow the same three citizens for several days. Balance every credit, meal and hour. Compare a saver, an occasional spender and a worker. Check who actually buys what, who goes without and whether any choice always wins by construction. Then vary the population, distance and supply. Keep the baseline and success measures fixed during each comparison.

**Later experiments.** Restore complete state when branching, including plans, inventories, relationships, memories and randomness. Let different human–AI teams compare the same starting conditions across many seeds. Track health, satisfaction, autonomy, deprivation, safety, distribution, resilience and governance costs before choosing any composite score. Look for cases where a simpler intervention preserves the result.

**AI participation.** Keep the citizen engine inspectable and independent of any model provider. Eventually support observation, inspection, pause, advance, rewind, branch, rule configuration, comparison and export. Preserve the difference between research access and governing authority.

**For the next conversation.** Stay in discovery until the collaborators choose to move into independent design. Discuss one consequential question at a time. Let the AI work out interactions and bring back contradictions, evidence and suggested simplifications. Record decisions separately from hypotheses. Begin with the unanswered question at the top of this document.

*Make forty people worth governing before giving the player the power to govern them.*
