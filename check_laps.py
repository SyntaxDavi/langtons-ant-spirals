"""Simulate a board and test that the ant keeps spiralling.   python check_laps.py board.txt [steps]

Rule: white = turn right, black = turn left; flip the square; step forward.
Board file: first line "row column direction" of the ant (0 up, 1 right, 2 down, 3 left), then the board, X = black.

This is a TEST on finitely many steps, not a proof. It checks that
  * the straight rails (turn sequence of period 32) keep coming back,
  * with k sides per lap, each lap lasts exactly 128 steps more than the lap before,
  * the 104-step highway never appears.
"""
import sys

MOVES = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def load(path):
    first, *rows = open(path).read().split("\n")
    r, c, d = map(int, first.split())
    return {(i, j) for i, row in enumerate(rows) for j, x in enumerate(row) if x == "X"}, r, c, d


def check(path, steps):
    black, r, c, d = load(path)
    start = len(black)
    turns = bytearray(steps)
    rail_ends, rail, highway = [], 0, 0
    for t in range(steps):
        here = (r, c)
        if here in black:
            black.remove(here)
            d = (d - 1) % 4
            turns[t] = 1
        else:
            black.add(here)
            d = (d + 1) % 4
        r += MOVES[d][0]
        c += MOVES[d][1]
        highway = highway + 1 if t >= 104 and turns[t] == turns[t - 104] else 0
        if highway >= 1040 and rail < 1040:
            return f"{path}: {start} black squares, HIGHWAY reached near step {t - 1040}"
        if t >= 32 and turns[t] == turns[t - 32]:
            rail += 1
        else:
            if rail >= 96:
                rail_ends.append(t)
            rail = 0
    for sides in range(4, 41):
        laps = [rail_ends[i + 2 * sides] - 2 * rail_ends[i + sides] + rail_ends[i] for i in range(len(rail_ends) - 2 * sides)]
        good = 0
        while good < len(laps) and laps[-1 - good] == 128:
            good += 1
        if good >= 5 * sides:
            first = rail_ends[len(laps) - good]
            return f"{path}: {start} black squares, {sides} sides, regular laps from step {first} to {steps} ({good // sides} laps compared)"
    return f"{path}: {start} black squares, no regular spiral found in {steps} steps"


if __name__ == "__main__":
    print(check(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1_000_000))
