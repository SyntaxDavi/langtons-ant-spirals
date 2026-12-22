"""Certificate for the family of square spirals (Theorem 2 of the paper), from the turn words alone.

    python verify_family.py                      check the slanted cut (Lemma 3) and the 21 base cases
    python verify_family.py 7 11 5 7 [out.txt]   certify one corner choice; optionally write its board
"""
import itertools
import sys

from spiral import START, P, Q, X, Rejected, certify, corner, need, walk


def sides(js, longest=60):
    """Shortest side lengths accepted by the certificate; (U) fixes n0 - n2 and n1 - n3."""
    a, b = js[0] - js[2], js[1] - js[3]
    u, v = -2 - 5 * a + b, -2 - a - 5 * b
    need(u % 4 == 0 and v % 4 == 0, "the rule on a and b fails: the lap does not close")
    u, v = u // 4, v // 4
    reason = None
    for n in range(2, longest + 10 * max(js)):
        ns = (n + max(u, 0), n + max(v, 0), n + max(-u, 0), n + max(-v, 0))
        try:
            return ns, certify([corner(j) for j in js], ns)
        except Rejected as error:
            reason = error
    raise reason


def check_c3(j):
    """Lemma 3: f = forward + left is <= 11 up to the first slanted period and >= 12 + 6j from the last one on;
    it is <= -1 on the last P before the corner. f is measured from the start of the corner."""
    word = corner(j) + P
    cells = [(x, y) for x, y in walk(word, 0, 0, START)[0]]
    begin, end = len(X), len(X) + 30 * (j + 1)
    while word[begin - 1] == word[begin + 29]:
        begin -= 1
    while word[end] == word[end - 30]:
        end += 1
    before, x, y, h = walk(P, 0, 0, START)
    need(h == START and max(a + b for a, b in before) - (x + y) <= -1, "slanted cut fails on the rail before the corner")
    f = [x + y for x, y in cells]
    need(max(f[: begin + 30]) <= 11 and min(f[end - 30 :]) >= 12 + 6 * j, f"slanted cut fails for j = {j}")


def board(path):
    """Squares whose first read is black."""
    first = {}
    for lap in path:
        for _, _, word, cells in lap:
            for turn, cell in zip(word, cells):
                first.setdefault(cell, turn)
    return {c for c, turn in first.items() if turn == "1"}


def write(path, name):
    black = board(path)
    xs, ys = [c[0] for c in black] + [0], [c[1] for c in black] + [0]
    rows = ["".join("X" if (x, y) in black else "." for x in range(min(xs), max(xs) + 1)) for y in range(max(ys), min(ys) - 1, -1)]
    with open(name, "w", newline="\n") as out:
        out.write(f"{max(ys)} {-min(xs)} {START}\n" + "\n".join(rows) + "\n")
    return len(black)


if __name__ == "__main__":
    if len(sys.argv) >= 5:
        js = tuple(map(int, sys.argv[1:5]))
        try:
            ns, (K, path) = sides(js)
        except Rejected as error:
            sys.exit(f"{js}: REJECTED ({error})")
        extra = f", board with {write(path, sys.argv[5])} black squares written" if len(sys.argv) > 5 else ""
        print(f"{js}: certified with sides n = {ns}, laps 0..{K} checked, {124 + 4 * sum(js)} black squares gained per lap{extra}")
    else:
        for j in range(1, 41):
            check_c3(j)
        print("slanted cut (Lemma 3) holds for j = 1..40; each further j adds 6 to everything after the slanted rail")
        seen = 0
        for js in itertools.product(range(5), repeat=4):
            a, b = js[0] - js[2], js[1] - js[3]
            if a % 2 or b % 2 or (a + b) // 2 % 2 == 0 or js != min(js[k:] + js[:k] for k in range(4)):
                continue
            ns, (K, _) = sides(js)
            seen += 1
            print(f"base case {seen:2}: j = {js}, n = {ns}, laps 0..{K} checked")
        need(seen == 21, "expected 21 base cases")
        print("all 21 base cases certified")
