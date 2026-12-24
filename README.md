# Langton's ant spirals

Finite starting boards on which Langton's ant spirals forever and never reaches the 104-step highway.

> **Status: not peer reviewed.** No mathematician has read the arguments and nothing here is formally verified.
> The work was done almost entirely by an AI. Please treat the results as claims to be tested.
>
> **Checked by others:** Bartosz Naskręcki's project [Langton's ant without a highway](https://nasqret.github.io/langton/) has checked the 233 board and the L board
> with two programs of its own, and both passed. This does not cover the other boards, the proof of claim 2 or the paper as a whole.

Rule used: on white turn right, on black turn left, flip the square, step forward.

## Claims

1. **Other outlines.** Ever-growing spirals shaped like an L (594 black squares, 6 sides), a plus (1142, 12 sides),
   a T (2888, 8 sides) and a staircase (3044, 8 sides). The notches have constant size, so from far away the outline looks more and more like a square.
2. **An infinite family of square spirals.** Each corner can be lengthened by repeating a 30-step piece. With corner
   counts j0, j1, j2, j3 >= 0 such a spiral exists whenever j0 - j2 and j1 - j3 are even and half of their sum is odd.
   Each lap adds exactly 124 + 4(j0 + j1 + j2 + j3) black squares and lasts 128 steps more than the previous one.
3. **A smaller seed.** The square spiral from 233 black squares. This is no longer close to the smallest: on 24 December 2026
   Peiyuan Cai published a start with [12 black squares](https://github.com/Peiyuan-Cai/langton-ant-spiral-12). Bartosz Naskręcki keeps a [list of all known starts](https://nasqret.github.io/langton/).

The proofs are in [the paper](paper/langton-ant-spirals.pdf), also on Hexagon as [2612.05796](https://hexagonmath.org/2612.05796v1). The first two claims are Theorems 1 and 2 there.

Interactive page: <https://syntaxdavi.github.io/langtons-ant-spirals/>

## Try it

Python 3, no packages needed:

    python verify_board.py boards/L_594.txt 2500000    certificate that this board spirals forever
    python verify_family.py                            certificate for the 21 base cases of claim 2
    python verify_family.py 7 11 5 7 my_board.txt      certify a corner choice and write a board for it
    python check_laps.py boards/L_594.txt 1000000      plain simulation; a test, not a proof

`spiral.py` holds the turn words and the certificate itself. Use 2500000 steps for the T and the staircase.
Board files: the first line is the ant's row, column and direction (0 up, 1 right, 2 down, 3 left, counted from zero);
then X is black and a dot is white. `boards/family/` holds the 21 base cases of claim 2, named by j0_j1_j2_j3.

## How this was made

Directed by Davi Arthur Muller (Brazil), who chose the problem and decided which directions to pursue. Claude, an AI model by Anthropic,
did the searching, the programming, the proofs and the writing. Other AI agents were asked to find mistakes.

## Credits

- **Benjamin Gundersen** published the first finite board that never reaches the highway (741 black squares, December 2026):
  [paper](https://zenodo.org/records/25382856), [code](https://github.com/404RubberDuck/langton-ant).
  Every spiral here uses the rail and left corner of that board. The paper already contains two corners of the family in claim 2
  (j = 0 and j = 2); its spiral is the case (0, 0, 0, 2). The 233 seed was found by working backwards from that board.
- **Ryo Morihara** published smaller seeds for that spiral (385 black squares, December 2026):
  [paper](https://hexagonmath.org/2612.04807v1). The idea of leaving free the squares whose colour no longer matters comes from there.
- **Yasushi Kawaguchi** published seeds with 239, 236 and 232 black squares on 21 and 22 December 2026, shortly before our 233:
  [post](https://community.wolfram.com/t/langtons-ant-the-expanding-spiral-seed-is-down-to-236-black-squares/28919). We did not know of them when we published.
- **Hao Ke** proved in October 2026 that a rail and a corner can make this ant spiral forever, on a background with infinitely many black squares:
  [paper](https://zenodo.org/records/23675965). So the idea "rail + corner = spiral" is not ours.
- **Victor Lutfalla** (2025) built growing rectangles, and families made by repeating one piece, for ants with other rules: [paper](https://arxiv.org/abs/2505.05426).
  Gundersen credits the geometric idea of the spiral to that construction.
- **Un-Abel-Ian-One** (December 2026) proved left turns, right turns and staircases for the 104-step highway: [code](https://github.com/Un-Abel-Ian-One/langtons-ant-lean).
- **Christopher Langton** introduced the ant (1986). **Leonid Bunimovich** and **Serge Troubetzkoy** proved that its path is always unbounded.
- **T. Kato** and **Y. Horihata** (Yonago College, 2022) saw a spiral with a slanted outline in simulations of a *modified* ant and proposed to look for one
  with the ordinary ant: [abstract, in Japanese](https://kosen-sympo.org/entry/files/upload/2022/221309.pdf).
- Earlier tracks with turns for the ordinary ant, each used once: **A. Gajardo, A. Moreira, E. Goles** ([2002](https://arxiv.org/abs/nlin/0306022)) and
  **T. Oishi** ([2026](https://zenodo.org/records/24939238)); for more general ants,
  **D. Maldonado, A. Gajardo, B. Hellouin de Menibus, A. Moreira** ([2017](https://arxiv.org/abs/1702.05547)). In the spirals here the corners are used again on every lap.

The people credited here have not reviewed or endorsed this work.

## Licence

Code: MIT ([LICENSE](LICENSE)). Text and boards: CC BY 4.0. The 741 board shown on the web page is Gundersen's, under its own MIT licence:
see [THIRD_PARTY.md](THIRD_PARTY.md).
