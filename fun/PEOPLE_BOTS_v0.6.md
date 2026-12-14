# eMeRGeNCe · Evolution 0.6
## The fourth bowl

December 14, 2026 · LuCiDeMeRGeNCe · A game design by THe BRaiD, with LuCiD (ChatGPT)

[Design history](README.md) · [Previous installment](PEOPLE_BOTS_v0.5.md) · [Full day script](experiments/fourth-bowl.md)

**All ten people eat. One bowl spoils. Two neighbours make plans to open a restaurant.**

The player changed one thing that afternoon. Nobody was allowed to have more than $10.

### A day in one street

Orin opens early. Mira cooks. Every two hours she finishes a bowl. Iven buys the first and goes home. That’s nearly his whole day.

Down the street, Tala takes Kai’s breakfast. Kai goes straight back to the kitchen and spends his last dollar replacing it. Suri waits to give a statement. By the time she reaches Orin’s counter, the second bowl is ready. She was going that way anyway.

At half past twelve, Linn buys the third. She plans to meet Eno at three to talk about opening a place of their own.

At **13:30**, Asha buys two cheap meals at the communal kitchen. She eats one. She promised to bring the other to Mira at two.

The player publishes the $10 ceiling. Asha has $11. Nia, already on patrol, meets her one block from the kitchen. Asha cooperates. The town retires one dollar. The stop takes twenty-five minutes.

At **14:15**, the player can see Asha walking toward the restaurant. **Mira can’t.** Her friend is late, their agreed wait has elapsed and the road looks empty from the counter. Mira leaves the fourth bowl unfinished and walks out to look for her.

They meet one block away. Mira eats and pays Asha the dollar she promised. Asha is over the limit again.

At **14:30**, Eno reaches the counter. He can see the bowl. He can’t buy it yet. He has exactly enough time to walk to his meeting, so he goes.

Mira finishes at **14:40**. Nobody else comes. That evening, Orin throws the bowl away.

Linn wants each partner to put up $4. Eno has $5. He can buy a $1 kitchen meal, keep $4 and say yes. They agree to meet tomorrow. No money has changed hands between them.

**Orin’s lost customer may become his competitor.**

### Rewind to 13:30

Keep the cast, street, appointments and applicable draws. Change only the rule in the first comparison. The last column tests a faster way of enforcing it.

| At nightfall | No ceiling | $10 ceiling, 25-minute stop | $10 ceiling, 20-minute stop |
| --- | ---: | ---: | ---: |
| People fed | 10 | 10 | 10 |
| Dollars collected | $0 | $1 | $1 |
| Asha’s balance | $12 | $11 | $11 |
| Fourth bowl ready | 14:30 | 14:40 | 14:30 |
| Orin’s sales revenue | $8 | $6 | $8 |
| Eno’s savings | $3 | $4 | $3 |
| Can both partners commit $4 today? | No | Yes | No |

Five minutes changes what Mira can see. At 14:15 in the shorter stop, Asha is already one square away. Mira stays at the stove. In the longer stop, Asha is two squares away. Mira gets a genuine choice.

The day is **an authored design exercise**. We chose the timing to expose a boundary. The [companion check](experiments/fourth_bowl.py) verifies the movements and accounts under those assumptions. It cannot tell us how often this story would happen in free play. A handshake today leaves tomorrow’s opening uncertain.

### What changes in the design

1. **Give each citizen a clock.** Dawn credits income and replenishes stock. People wake at different times. Mira usually eats in the afternoon. A shift, an appointment or a new observation can interrupt a routine. Quiet stretches count as ordinary life.
2. **Let promises create appointments.** Record who expects what, where, when and how long they’ll wait. A missed meeting gives someone a reason to check. The cause stays unknown until they learn it. Use the same mechanism for a meal, a shift, a loan or a partnership.
3. **Keep unfinished work.** Two five-minute walks delay a bowl by ten minutes. A rule can affect another citizen through the time it consumes, even after enforcement succeeds. Track the customer who asked and left.
4. **Let the player see more than the citizens.** Keep all forty numbered squares on the board. Give the player time to spot a missed connection, then enough evidence to explain it. Let the player change a general rule and compare the same moment again.

The first playable pass crowded too much activity into the morning. The next test should spread ordinary routines across the day and preserve the interruptions that matter. Keep the earlier [morning](PEOPLE_BOTS_v0.5.md) as a worked example. This day explores a later society with a staffed restaurant and a funded patrol. The standard game still opens with forty homes and a single kitchen.

**Where to resume** — At normal viewing speed, can a player see why Mira leaves while Asha is plainly on the way? Try that moment among forty moving citizens before adding another motive. Keep the session ending open for playtesting.

[Read the ten parts, decisions and staging notes](experiments/fourth-bowl.md) · [Return to Fun](README.md)
