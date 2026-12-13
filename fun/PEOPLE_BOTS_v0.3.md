# People Bots · Evolution 0.3
## The player makes rules. The society enacts them.

December 13, 2026 · LuCiDeMeRGeNCe · Human–AI design collaboration with LuCiD (ChatGPT)

[Current model and history](README.md) · [Previous evolution](PEOPLE_BOTS_v0.2.md) · [Decision guide](experiments/market-guide.md)

**Status** — Design checkpoint. Two small demonstrations illustrate parts of the model. The full economy and live rule system remain to be built.

### What the player does

A citizen has bought the entire kitchen stock. Forty people had enough money for a meal. One has all the food.

You can let the day unfold. You can pause and look at the transaction. You can rewind to the moment before the purchase, introduce a rule and watch the same morning play out again. Perhaps a limit protects the late arrivals. Perhaps it also stops a neighbor collecting meals for people who cannot make the trip.

**You can change the rules in real time. You cannot edit the board.** If the problem is a fortune, you cannot select its owner and reduce her balance. You have to decide what rule you want, give society a way to carry it out and see whether it works.

### What “immutable” means

The first game starts on one fixed board. The initial layout and the mechanics that advance the world are fixed for the run. The society can change that world through its own actions. A citizen can build a restaurant, spend savings, lose a job or go to jail. Every change needs a cause in the simulation.

| The player can… | The player cannot… |
| --- | --- |
| Observe, pause, inspect a decision and rewind | Move a citizen, replace a building or replenish stock by hand |
| Introduce, revise or repeal a rule with general conditions | Target a named citizen for an arbitrary gain, loss or punishment |
| Specify how a rule is communicated, funded and put into effect | Conjure staff, grant an institution knowledge it lacks or force compliance |
| Compare the original history with a changed one | Edit scores, choose an action for a citizen or reroll an inconvenient result |

An AI acting for the player has the same limits. In a future edition, different starting layouts, levels or configurable scenarios could be chosen before a run. During play the starting conditions remain recoverable.

### Time and replay

1. **Notice.** Watch events as they happen. Select a citizen or transaction to see the relevant history. Pausing stops simulation time.
2. **Choose the moment.** Introduce a rule while the world runs, while paused or after rewinding. Show exactly when it takes effect. A later rule cannot silently undo an earlier transaction.
3. **Empower the rule.** Identify who can act, what they can know, what they need and who bears the cost. Show missing dependencies. A voluntary rule may rely on citizens alone.
4. **Watch.** Citizens respond according to their opportunities, information, scores and dice. Trace the difference between the rule on record and what actually happened.
5. **Compare.** Preserve the original history when a change creates a branch. Replaying without a change should reproduce the same results.

For implementation, record rule changes at a visible simulation step. Restore the full state when rewinding, including plans, memories, relationships, ownership claims, inventories, institutional records and randomness. Keep comparable random draws stable across branches. An extra conversation should not reshuffle unrelated decisions across town.

### A fortune above the threshold

Suppose the player wants someone with a large fortune to surrender part of it. Here is one **illustrative rule**. None of these numbers is a default.

> At day’s end, every citizen owes the community one quarter of the cash she holds above $100.

Someone with $140 owes $10. Someone with $100 owes nothing. That calculation establishes an obligation. The $10 remains in its owner’s possession until a transfer occurs.

| Question | What the player should be able to discover |
| --- | --- |
| How does anyone know the balance? | A declaration, an authorized record or no usable information |
| Who collects? | Citizens might pay voluntarily. A collector needs authority, time and possibly wages. |
| Where does payment go? | A named fund receives exactly what the payer transfers. |
| What if someone refuses? | An unpaid obligation can persist. A response depends on the powers and capacity actually in place. |
| Did it work? | Compare the amount due, the amount known to the institution, the amount received, costs and changes in behavior. |

The player might see $140 in the history while the collector has no reliable balance at all. That difference is part of the game. A public rule and an effective institution are separate achievements.

## The first board

| Starting condition | Working specification |
| --- | --- |
| Population | 40 citizens with 40 minimal dwellings and local line of sight |
| Shared facility | One community kitchen. No private firms, jobs, police stations or jails at the outset |
| Universal basic income | $2 per citizen per day, paid as money |
| Basic nutrition | One whole food unit sustains a typical citizen for one game day. The kitchen charges $1 per unit. |
| Kitchen stock | Refill to 80 at dawn. If 10 remain, add 70. The kitchen needs no labor and its stock never spoils. |
| Purchases | Any whole quantity the customer can afford while stock lasts. No minimum or personal ceiling. Someone with $80 can buy all 80 units. |
| Private food | Perishable, including purchases taken home from the kitchen. Shelf life remains to be tuned. |

The daily allowance leaves $1 to save or spend after one basic meal, provided the citizen can obtain it. The earlier half-unit convention and proposed purchase cap are retired. **A purchase cap is now a possible player intervention.** The supply target of 80 is a starting assumption to test.

The fixed board and the population’s scores are separate decisions. The current preference is to roll scores at setup and preserve them throughout that run. A deliberately selected cast or a reproducible seed may make a better first level. **Keep this choice open.** Whichever method is chosen, rewinding never regenerates the population.

## A small set of connected mechanics

### People

Use six working tendencies on a 0–10 scale. **Greed, honor, compassion, foresight, risk tolerance and sociability** combine with a citizen’s current agenda, available time, needs, knowledge and opportunities. Keep occupational talent separate and fixed initially. Derive context-specific judgments when needed. Avoid permanent moral labels.

The engine determines what is physically possible. Rules establish permissions and obligations. Where violations are possible, citizens may disregard a rule. A legal prohibition on theft leaves room for theft, reporting, investigation and failure to act. A transaction actually refused by an empowered seller can prevent a sale.

**The question from 0.2 is answered.** Some citizens can sustain contentment without paid work by managing basic income well. Others find the same life intolerable. Preserve that variation while testing whether we need a separate satisfaction index. A citizen might save for a better dwelling, splurge on one evening or prefer a free afternoon. A middle mix of goods is a candidate benchmark. “Delight” remains a possible name for the upper range.

A person may tolerate losing half her own income and still vote and pay to protect someone else. Honor can motivate fairness even toward a wealthy victim. Compassion may add urgency when the loss causes hardship. A society may tolerate persistent exploitation if too few citizens support a response.

### Enterprise

- **Ownership.** Citizens save, invest and own establishments and inventory. Partners can pool funds to start a high-grade business early, share gains and risk losses. Test whether a group can open a gourmet restaurant by the second turn, before enough customers can afford it.
- **Quality.** Food, luxury goods and art or culture each have three levels. A basic restaurant can match the kitchen’s $1 meal and compete on walking distance. Investment improves the premises. Exceptional quality should attract strong demand within actual budgets.
- **Labor.** One full worker-day produces four meals. Two produce eight at the same grade, all else equal. An owner can work, hire or do both. No compulsory initial hire or separate capacity upgrade. Work costs time and attention, can cause fatigue and leaves less time to watch over possessions.
- **Talent proposal.** Test whether an exceptional cook can raise the quality of her output by one level, up to grade three. Check whether upgrading the premises still has value. Training is deferred.
- **Risk.** Unsold private food consumes effort and can spoil. Underproduction loses potential sales. Track requests separately from demand nobody observed. Compare prices, travel, availability, earnings, wages, savings and free time. Account for the source of daily payments and the destination of spending.
- **Scope.** Share one business model across restaurants, workshops and cultural venues where possible. Housing upgrades may improve recovery. Start with direct sales if a separate market adds no useful choice. Defer detailed connectivity and surveillance.

### Cooperation and public order

A citizen can share food, ask for help or check on someone who has missed a familiar gathering. A concern can be mistaken. A visit takes time. Someone nobody knows may go hungry unnoticed.

Keep theft uncommon overall while allowing a few citizens to consider it regularly. An individual may reoffend after release. Do not impose a crime quota. Separate a contemplated act, an attempt, an actual transfer, a witness’s knowledge, a report and a finding.

Public policing depends on sufficient collective support. The player can establish the process. Citizens still decide whether to support it. Officers come from the population, retain their personalities and need time and resources. Funding, patrols, adjudication, detention and release must have visible consequences. Private groups may pool wealth to hire protection. Allow competing claims and stalemates. Warfare is outside the design.

### Decisions a player can follow

Collect intended actions from the same moment before settling conflicts. Publish how ties are resolved. For each important event, show the citizen’s agenda, observed facts, eligible actions, relevant tendencies, derived threshold, die roll and outcome. Keep the world’s history, personal beliefs and institutional knowledge separate.

One daily D20 and one draw per meaningful opportunity remain alternatives. Repeated rolls every moment can make a rare act nearly certain. One shared daily roll can link unrelated choices. Test both before committing. The player controls neither method during play.

Pair temporary colors with action labels. Change stockpiles and balances when goods or money move. Show a dwelling improvement when construction finishes. Show a patrol responding only when it receives a report and can respond. Let an AI summarize the recorded decisions. State what the model leaves out.

## What exists and what comes next

| Evidence | Scope |
| --- | --- |
| [The Missing Dinner](experiments/README.md) | Earlier fixed-supply experiment on finding food, planning and travel. Its forty-ration setup predates this economy. |
| [A Loaf at the Market](experiments/market-guide.md) | Worked decision guide for Bots 5, 7 and 32. The chosen dice and scenario switches are teaching controls, unavailable to a player in the proposed game. |

Neither demonstration tests the full economy, live rules or governance. No claim about real human behavior follows from the example scores.

**Next design task.** Keep the moving parts fixed. Trace a single kitchen buyout, then replay it with a proposed purchase rule. Compare a request for voluntary restraint with a kitchen that can actually track and limit sales. Watch who eats, who cannot collect for someone else, what the rule costs and where it fails. Use three citizens to check the logic before trying forty.

**For the next session or AI.** Start from this checkpoint. Handle the detailed calculations and edge cases independently. Bring back one consequential question at a time. Revisit random versus curated starting scores after trying both. Record new decisions separately from hypotheses and preserve earlier versions.

[Return to the evolution record](README.md)
