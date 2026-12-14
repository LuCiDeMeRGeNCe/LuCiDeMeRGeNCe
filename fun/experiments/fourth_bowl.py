"""Check the authored Fourth Bowl scene with Python 3. Run without -O.

No random simulation. Waypoints imply waiting or walking at one block per tick.
Numbers are minutes past midnight. Negative blocks are west of the shop.
"""
from collections import Counter

HOME = [None, -4, -1, 2, 4, 3, 5, -3, 7, -2, 1]
OPEN = [0, 0, 2, 1, 0, 0, 2, 1, 11, 4, 3]


def street(delay):
    # (time on a 24-hour clock, street block)
    routes = {
        1: [(610, -4), (630, 0)],
        2: [(525, -1), (600, 6), (630, 0), (1445, 0), (1450, -1)],
        3: [(830, 2), (850, 6), (900, 6), (935, -1), (1005, 5),
            (1015, 5), (1025, 7), (1110, 7), (1120, 5), (1125, 5),
            (1220, -6), (1240, -6), (1335, 5)],
        4: [(950, 4), (955, 5), (1000, 4)],
        5: [(935, 3), (950, 6), (955, 5), (1000, 6), (1005, 5),
            (1010, 5), (1020, 3)],
        6: [(1010, 5), (1035, 0), (1100, 5)],
        7: [(815, -3), (830, 0), (845, -3)],
        8: [(1325, 7), (1330, 6), (1335, 5)],
        9: [(1220, -2), (1230, 0), (1240, -2), (1440, -2), (1500, -6),
            (1510, -6), (1530, -2)],
        10: [(1425, 1), (1430, 0), (1500, -6), (1510, -6)]
    }
    pos = {}
    for person, points in routes.items():
        pos[person] = {0: HOME[person]}
        for hhmm, block in points:
            walk(pos[person], hhmm // 100 * 60 + hhmm % 100, block)
    release = 815 + delay
    walk(pos[3], release, 5)
    walk(pos[3], release + 55, -6)
    walk(pos[3], 900, -6)
    walk(pos[3], 940, 2)
    walk(pos[8], release, 5)
    walk(pos[8], min(855, release + 25), max(0, 5 - (855 - release) // 5))
    return pos


def walk(route, end, dest):
    start = max(route)
    here = route[start]
    assert end >= start and (end - start) % 5 == 0
    if dest != here:
        assert abs(dest - here) * 5 == end - start
    step = (dest > here) - (dest < here)
    for tick in range(start + 5, end + 1, 5):
        route[tick] = route[tick - 5] + step


def check(delay, draw=9):
    assert delay in (0, 5, 10, 15, 20, 25)
    p = street(delay)
    # Zero is the no-law branch. The other cases use the same $10 rule.
    # Delivered by 14:15, or just one block away on the approach.
    near = 840 + delay <= 855 or p[8][855] <= 1
    leave = not near and draw <= 2 * (7 + 2 - 3)
    walk(p[1], 855, 0)
    if leave:
        walk(p[1], 860, 1)
        walk(p[1], 865, 0)
    meet = 860 if leave else 840 + delay
    walk(p[8], meet, int(leave))
    walk(p[8], meet + 5 * (7 - int(leave)), 7)
    finish = 390 + 4 * 120 + 10 * leave
    walk(p[1], finish, 0)
    walk(p[1], finish + 20, -4)
    sold = finish <= 900 - 6 * 5
    if sold:
        walk(p[10], 945, 1)
    else:
        walk(p[10], 970, 6)
        walk(p[10], 995, 1)
    for i, route in p.items():
        assert route[max(route)] == HOME[i]
        walk(route, 1440, HOME[i])

    assert p[5][595] == p[4][595] == p[6][595] == 5
    assert abs(p[3][595] - 5) > 1
    assert p[5][605] == p[6][605] == p[3][605]
    contacts = [t for t in range(610, 685, 5) if abs(p[3][t] - p[4][t]) <= 1]
    assert 610 in contacts and 640 not in contacts and 680 in contacts
    assert 680 - 610 >= 60 and 6 < 11 + 8 - 6 <= 16
    assert abs(p[3][810] - p[8][810]) > 1 and p[3][815] == p[8][815]
    assert p[1][meet] == p[8][meet]
    assert p[1][finish] == p[2][finish] == 0 and p[10][870] == 0
    assert sum(p[1][t] == p[1][t+5] == 0 for t in range(390, finish, 5)) == 96
    assert p[9][900] == p[10][900] == -6

    cash = {i: OPEN[i] + 2 for i in p}
    cash.update(watch=2, kitchen=0, retired=0)
    stock, meals, eaten = 80, Counter(), Counter()
    batches = [510, 630, 750, finish]

    def pay(a, b, n):
        assert cash[a] >= n
        cash[a] -= n
        cash[b] += n

    def buy(i, t, n=1):
        nonlocal stock
        assert p[i][t] == 6 and stock >= n
        pay(i, 'kitchen', n)
        stock -= n
        meals[i] += n

    def serve(i, t):
        assert p[i][t] == p[2][t] == 0 and batches.pop(0) <= t
        pay(i, 2, 2)
        meals[i] += 1

    def eat(i):
        assert meals[i] > 0
        meals[i] -= 1
        eaten[i] += 1

    buy(2, 360)
    eat(2)
    serve(7, 510)
    eat(7)
    buy(3, 530)
    eat(3)
    buy(5, 590)
    assert meals[5] == 1 and 5 <= 2 * (8 + 6 - 4 - 7)
    meals[5] -= 1
    meals[4] += 1
    eat(4)
    buy(5, 600)
    eat(5)
    serve(6, 635)
    eat(6)
    assert 7 <= 2 * (5 - 1) and 8 <= 2 * (7 - 1)  # report, corroborate
    pay(4, 5, 1)
    serve(9, 750)
    eat(9)
    buy(8, 810, 2)
    eat(8)
    assert [i for i in p if cash[i] > 10] == [8]
    if delay:
        pay(8, 'retired', cash[8] - 10)
    meals[8] -= 1
    meals[1] += 1
    assert 11 <= 2 * 9  # honour the repayment
    pay(1, 8, 1)
    eat(1)
    if sold:
        serve(10, 870)
        eat(10)
    pay(2, 1, 3)
    pay('watch', 3, 2)
    # Keep $1 for food if still hungry. A handshake moves no money.
    ready = min(cash[i] - (not eaten[i]) for i in (9, 10)) >= 4
    if ready:
        assert 7 <= 2 * (6 + 2 - 3)  # accept the meeting
    if not sold:
        assert 10 <= 2 * (8 - 2)  # keep today's appointment
        buy(10, 970)
        eat(10)
    spoiled = len(batches)
    assert sum(cash.values()) == sum(OPEN) + 20 + 2 == 46
    assert eaten == Counter(p.keys()) and not any(meals.values())
    assert 80 - stock + 4 == sum(eaten.values()) + spoiled
    assert ready == (not sold) and cash[8] == 12 - bool(delay)
    if delay:
        assert not any(abs(p[3][t] - p[8][t]) <= 1 for t in range(875, 901, 5))
    return (delay, draw, leave, finish, stock, spoiled, ready, [cash[i] for i in p])


if __name__ == '__main__':
    print('delay, draw, left, finish (min), kitchen, spoilage, can pledge, balances')
    for minutes in (0, 5, 10, 15, 20, 25):
        print(check(minutes))
    print(check(25, 13))
