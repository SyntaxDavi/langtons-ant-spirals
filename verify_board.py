"""Certificate that the ant on a given finite board spirals forever and never reaches the highway.

    python verify_board.py boards/L_594.txt [steps]

1. Simulate the board and split the turns into laps: four growing rails and the words between them.
2. Certify those words with spiral.certify (Section 5 of the paper): laps growing forever come from a finite board.
3. Check that THIS board follows them: the simulated turns equal the predicted ones on laps 0..J-1, where no lap
   from J on touches a square that was black when lap 0 began. From then on every new square is white, as predicted.
"""
import sys

from spiral import HEADINGS, START, P, Rejected, certify, first_clear_lap, laps, need


def load(path):
    first, *rows = open(path).read().split("\n")
    r, c, d = map(int, first.split())
    return {(j, -i) for i, row in enumerate(rows) for j, x in enumerate(row) if x == "X"}, c, -r, d


def simulate(black, x, y, h, steps):
    """Turns of the ant, and its final state; the set black is changed in place."""
    turns = bytearray(steps)
    for t in range(steps):
        if (x, y) in black:
            black.remove((x, y))
            turns[t] = 1
            h = (h + 3) % 4
        else:
            black.add((x, y))
            h = (h + 1) % 4
        x += HEADINGS[h][0]
        y += HEADINGS[h][1]
    return "".join("01"[t] for t in turns), x, y, h


def rails(turns):
    """Maximal stretches [a, b) of period 32 with at least four periods."""
    found, a = [], 0
    for t in range(32, len(turns)):
        if turns[t] != turns[t - 32]:
            if t - a >= 128:
                found.append((a, t))
            a = t - 31
    return found


def candidates(turns):
    """Yield (time, corner words, n) for possible starts of lap 0."""
    runs = rails(turns)
    for k in range(4, 41):  # rails per lap
        ends = [b for _, b in runs]
        good = len(runs) - 2 * k
        while good > 0 and ends[good - 1 + 2 * k] - 2 * ends[good - 1 + k] + ends[good - 1] == 128:
            good -= 1
        if len(runs) - 2 * k - good >= 3 * k:
            break
    else:
        raise Rejected("no regular laps found")
    for i in range(good, len(runs) - 2 * k):
        size = [b - a for a, b in runs[i : i + 2 * k + 1]]
        grow = [q for q in range(k) if size[q + k] == size[q] + 32]
        if grow[:1] != [0] or len(grow) != 4 or any(size[q + k] != size[q] for q in range(k) if q not in grow):
            continue
        blocks = []
        for q in grow + [k]:
            a, b = runs[i + q]
            while turns[a : a + 32] != P:
                a += 1
            blocks.append((a, (b - a) // 32))
        words = [turns[blocks[q][0] + 32 * blocks[q][1] : blocks[q + 1][0]] for q in range(4)]
        yield blocks[0][0], words, [n for _, n in blocks[:4]], k


def verify(path, steps):
    black, x, y, h = load(path)
    count = len(black)
    turns = simulate(set(black), x, y, h, steps)[0]
    reason = Rejected("no regular laps found")
    for start, words, ns, k in candidates(turns):
        try:
            K, path0 = certify(words, ns)
        except Rejected as error:
            reason = error
            continue
        now = set(black)
        _, x0, y0, h0 = simulate(now, x, y, h, start)
        # board at the start of lap 0, in the frame of the words
        cells = [(a - x0, b - y0) for a, b in now]
        for _ in range((START - h0) % 4):
            cells = [(b, -a) for a, b in cells]
        J = max(K, first_clear_lap(path0[0], cells))
        predicted = "".join(part[2] for lap in laps(words, ns, J) for part in lap)
        need(start + len(predicted) <= len(turns), f"simulate more steps: {start + len(predicted)} needed")
        need(turns.startswith(predicted, start), "the board does not follow the predicted laps")
        return f"{path}: CERTIFIED. {count} black squares, {k} sides, laps from step {start}, K = {K}, J = {J}, {start + len(predicted)} steps compared"
    raise reason


if __name__ == "__main__":
    try:
        print(verify(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1_000_000))
    except Rejected as error:
        sys.exit(f"{sys.argv[1]}: NOT CERTIFIED ({error})")
