// Run with Node.js from this checkout. No packages or network access required.
const assert = require('node:assert/strict')
const {readFileSync} = require('node:fs')
const {join} = require('node:path')
const {runInNewContext} = require('node:vm')
const html = readFileSync(join(__dirname, 'missing-dinner.html'), 'utf8')
const engine = html.match(/<script id="engine">([\s\S]*?)<\/script>/)
assert.ok(engine, 'Cannot locate the experiment engine')
const simulate = runInNewContext(engine[1] + '\nrun', {})

const cases = [
  ['Solo discovery', false, 0, [2173, 1267, 2250, 2958]],
  ['Directions', true, 0, [3661, 1528, 3265, 3641]],
  ['Missed dinner', true, 1, [3661, 1528, 3287, 3959]],
  ['Round trip', true, 2, [3661, 1528, 3279, 3968]]
]
console.log('Mean citizens out of 40 | know D1 | ate D1 | ate D2 | ate D5')
for (const [name, talk, rule, expected] of cases) {
  const totals = [0, 0, 0, 0]
  for (let seed = 1; seed <= 100; seed++) {
    const {stats} = simulate(seed, talk, true, false, rule)
    assert.equal(stats.length, 5)
    for (const [i, day] of stats.entries()) {
      assert.equal(40 + (stats[i - 1]?.stored ?? 0), day.fed + day.food + day.stored)
      assert.ok(day.known >= (stats[i - 1]?.known ?? 0) && day.known <= 40)
    }
    const row = [stats[0].known, stats[0].fed, stats[1].fed, stats[4].fed]
    row.forEach((value, i) => { totals[i] += value })
  }
  assert.deepEqual(totals, expected, name)
  console.log(name, totals.map(n => (n / 100).toFixed(2)).join(' | '))
}

for (const rule of [0, 1, 2]) {
  const {frames, stats} = simulate(17, true, true, true, rule)
  assert.equal(frames.length, 160)
  assert.deepEqual(stats, simulate(17, true, true, false, rule).stats)
  const citizen = frames[159].bots[14]
  assert.equal(citizen.learn, 'Saw the site on day 1 at 17:00')
  assert.equal(citizen.miss, rule === 0 ? 5 : 2)
  if (rule === 0) assert.match(frames[44].bots[14].note, /Need 21 turns, have 20/)
  else assert.ok(frames[95].bots[14].dinner)
}
console.log('Passed 400 runs and the seed 17 Citizen 15 checks.')
