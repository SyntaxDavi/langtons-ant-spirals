"""Turn words, the geometry of a lap, and the finite certificate (Section 5 of the paper).

Turn 0 = the ant reads white and turns right; turn 1 = it reads black and turns left.
"""

P = "11110100001111010000101111000010"
X = "0001011000011010101010100100111100111100100001000011110100110100111100111100100001010011010110000110110000110000110100001011110000100100001111010000100001111010100100001111010000100001111010"
Q = "100100001111010000100001111010"
Z = "0001011001011001111001101000010110011001011000011010011010000111101000010111100001011110100001111010000101111000010"
HEADINGS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # north, east, south, west as (east, north)


class Rejected(Exception):
    pass


def need(condition, message):
    if not condition:
        raise Rejected(message)


def walk(word, x, y, h):
    """Squares on which the turns of word are made, and the state afterwards."""
    cells = []
    for turn in word:
        cells.append((x, y))
        h = (h + (3 if turn == "1" else 1)) % 4
        x += HEADINGS[h][0]
        y += HEADINGS[h][1]
    return cells, x, y, h


START = next(h for h in range(4) if walk(P, 0, 0, h)[1:] == (4, 0, h))  # heading for which P moves 4 east


def corner(j):
    return X + Q * (j + 1) + Z


def local(i, cell):
    """(x_i, y_i): along side i and to its left. Sides 0, 1, 2, 3 run east, north, west, south."""
    d, r = cell
    return [(d, r), (r, -d), (-d, -r), (-r, d)][i]


def laps(corners, ns, count):
    """The laps  P^(n0+m) corner0  P^(n1+m) corner1  P^(n2+m) corner2  P^(n3+m) corner3  for m < count, as lists of (part, i, word, cells); part is 'side' or 'corner'."""
    x, y, h = 0, 0, START
    result = []
    for m in range(count):
        lap = []
        for i in range(4):
            for part, word in (("side", P * (ns[i] + m)), ("corner", corners[i])):
                cells, x, y, h = walk(word, x, y, h)
                lap.append((part, i, word, cells))
        result.append(lap)
    return result


def first_clear_lap(lap0, cells):
    """A K such that no lap m >= K visits any of the given squares (y_i drops by 2 per lap on side i and corner i)."""
    K = 1
    for i in range(4):
        top = max(local(i, c)[1] for k in (2 * i, 2 * i + 1) for c in lap0[k][3])
        bottom = min(local(i, c)[1] for c in cells)
        K = max(K, (top - bottom) // 2 + 1)
    return K


def certify(corners, ns):
    """Raise Rejected unless (U), (C1), (C2) and the finite certificate hold for four corner words. Returns (K, laps)."""
    need(all(w and set(w) <= {"0", "1"} for w in corners), "corner words must be nonempty and use only 0 and 1")
    need(min(ns) >= 2, "sides too short")
    first, second = laps(corners, ns, 2)
    # directions: sides 0, 1, 2, 3 run east, north, west, south, on lap 0 and on lap 1
    for lap in (first, second):
        for i in range(4):
            a, b = local(i, lap[2 * i][3][0]), local(i, lap[2 * i][3][32])
            need((b[0] - a[0], b[1] - a[1]) == (4, 0), "(U) fails: a side runs in the wrong direction")
    # (U) corner i moves by (+2, -2) in local coordinates from lap 0 to lap 1, hence between any two laps
    for k in range(1, 8, 2):
        i = first[k][1]
        a, b = local(i, first[k][3][0]), local(i, second[k][3][0])
        need((b[0] - a[0], b[1] - a[1]) == (2, -2), "(U) fails: the lap does not close")
    # (C1), (C2): choose the origin O, then test every square of lap 0
    lo, hi = [-10**9] * 2, [10**9] * 2

    def at_least(axis, cells):
        hi[axis] = min(hi[axis], min(c[axis] for c in cells) - 4)

    def at_most(axis, cells, gap=4):
        lo[axis] = max(lo[axis], max(c[axis] for c in cells) + gap)

    chain = first + second[:1]
    for i in range(4):
        side = first[2 * i][3]
        big = first[2 * i][3][-32:] + first[2 * i + 1][3] + chain[2 * i + 2][3][:32]
        [lambda: at_most(1, side), lambda: at_least(0, side), lambda: at_least(1, side), lambda: at_most(0, side)][i]()
        if i in (0, 1):
            at_least(0, big)
        else:
            at_most(0, big)
        if i in (1, 2):
            at_least(1, big)
        else:
            at_most(1, big)
    at_most(0, first[0][3][:32], 1)  # the very first period has no corner before it: x_0 < 0 is enough
    need(lo[0] <= hi[0] and lo[1] <= hi[1], "(C1) or (C2) fails: opposite sides too close")
    # K: from lap K on, no square of lap 0 is visited (y_i drops by 2 per lap on side i and corner i)
    everything = [c for part in first for c in part[3]]
    K = first_clear_lap(first, everything)
    # finite certificate: colours alternate on laps 0..K, and squares first met on lap K are white
    path = laps(corners, ns, K + 1)
    colour = {}
    for m, lap in enumerate(path):
        for _, _, word, cells in lap:
            for turn, cell in zip(word, cells):
                if cell in colour:
                    need(colour[cell] != turn, f"a square is read twice with the same colour on lap {m}")
                elif m == K:
                    need(turn == "0", "a new square is read black on lap K")
                colour[cell] = turn
    return K, path
