# Experiment 01 · The Missing Dinner

December 13, 2026 · [People Bots history](../README.md) · [Design evolution 0.2](../PEOPLE_BOTS_v0.2.md)

**Question** — If forty rations arrive for forty people, what separates knowing where food is from eating dinner?

This is a standalone experiment from the first design stage. It predates the proposed economy. Each ration here feeds one citizen for one day. Later food units, incomes and prices play no part in these results.

## Replay one decision

1. Open [missing-dinner.html](missing-dinner.html) on GitHub, choose **Download raw file** and open the downloaded HTML in a browser with JavaScript enabled. Everything runs locally.
2. Start at seed 17, Citizen 15, noon on day two. Her home is ten steps away. She first saw the site at 17:00 on day one and planned to arrive at that hour again. Leaving at noon gives her twenty half-hour turns. Ten steps out, one pickup and ten steps back require twenty-one.
3. With **Learn at an empty site**, she cancels the trip. Since she never attempts collection at an empty site, the plan never changes. She misses all five dinners.
4. Select **Learn at a missed dinner** or **Plan the round trip** without changing the seed. Both variations let her eat on day three. The rule changes for everyone in the population.

## Reproduce the comparison

Use **Run 400 simulations** in the HTML. Alternatively, from the repository root with a recent Node.js installation, run the following command.

```sh
node fun/experiments/check-missing-dinner.cjs
```

The [check script](check-missing-dinner.cjs) runs the engine embedded in the HTML. It verifies the table, food balances, location memory, the five-day trace for Citizen 15 and agreement between recorded and unrecorded runs for that seed. No package installation is required.

The four conditions use the same 100 starting seeds, numbered 1 through 100. All retain the option to save a ration. Figures are mean counts out of 40 at the end of the specified day.

| Condition | Know site, day 1 | Ate, day 1 | Ate, day 2 | Ate, day 5 |
| --- | ---: | ---: | ---: | ---: |
| Independent discovery, learn at empty site | 21.73 | 12.67 | 22.50 | 29.58 |
| Share directions, learn at empty site | 36.61 | 15.28 | 32.65 | 36.41 |
| Share directions, learn at missed dinner | 36.61 | 15.28 | 32.87 | 39.59 |
| Share directions, plan round trip | 36.61 | 15.28 | 32.79 | 39.68 |

The final two conditions are separate alternatives to the second. The last one retains learning at an empty site and limits planned arrival to the latest feasible pickup. The small difference between their means does not establish that one generally performs better.

## Conditions that shape the result

- Forty distinct homes on a 13 × 13 grid. Everyone starts empty-handed. The central site receives 40 rations at noon. A day runs from 06:00 to 22:00 in 32 half-hour turns.
- The open site is visible within two steps, even when empty. A citizen can share directions within one step. One attempt per eligible ordered pair per day uses a fixed individual probability from 10% to 90%. Listeners can relay directions the next turn.
- Citizens explore less-visited neighbors, travel one square per turn and must return home. Pickup costs one turn. Contested pickups use a seeded order. Half the population in expectation targets a second ration. Personal reserves carry over. Uncollected food expires.
- Every day, opening personal stocks plus 40 must equal meals eaten plus closing personal stocks plus expired rations. The engine also checks that everyone returned home.
- Travel speed and appetite are identical. Accurate directions are free. There is no crowding, illness, death, food donation, payment, production, public policy or live AI. A missed meal is counted. It has no physiological consequences here.

These results concern the specified mechanics. Change the assumptions and rerun before generalizing. Keep this baseline available when the design changes.

## Related work considered during design

- [NetLogo’s Sugarscape 3 Wealth Distribution](https://ccl.northwestern.edu/netlogo/models/Sugarscape3WealthDistribution) illustrates local observation, resource growth and metabolism.
- [The AI Economist](https://arxiv.org/abs/2108.02755) and its [Foundation implementation](https://github.com/salesforce/ai-economist) informed the distinction between participant and planner observations and the importance of execution order.
- [Need-based transfers on a network](https://doi.org/10.1016/j.evolhumbehav.2014.12.003) motivated questions about whom to ask for help. Unsolicited welfare visits remain a proposed extension.
