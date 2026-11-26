"""
PAYPAL (Karat round) - Board Game with Teleporters
==================================================

PROBLEM
-------
A board game has squares numbered 0 .. last_square.

On each turn a player:
  1. Rolls a die numbered 1 .. die_sides.
  2. Moves forward by the rolled amount.
  3. If the move would go past last_square, the player stops ON last_square
     (you can't overshoot the end).
  4. If the square they land on has a teleporter, they jump to its destination.
     Only ONE teleporter is followed per turn. If the destination also has a
     teleporter, it is NOT chained.

Teleporters are given as strings "from,to", for example:
    ["3,1", "4,2", "5,10"]
      3 -> 1  (goes backward, like a snake)
      4 -> 2  (goes backward)
      5 -> 10 (goes forward, like a ladder)

PART 1: Write a function that returns every square a player can end up on
after ONE turn, given the teleporters, die_sides, start square and last_square.

PART 2 (common follow-up): Can the player reach last_square at all? If so,
what is the minimum number of turns? (Teleporters can send you backward, so
some boards loop forever and can't be won.)


WALKTHROUGH OF PART 1
---------------------
teleporters = ["3,1", "4,2", "5,10"], die_sides = 6, start = 0, last_square = 20

    roll  lands on  teleporter?  final square
    ----  --------  -----------  ------------
     1       1         no             1
     2       2         no             2
     3       3        3 -> 1          1
     4       4        4 -> 2          2
     5       5        5 -> 10        10
     6       6         no             6

    Unique results -> {1, 2, 6, 10}


SAMPLE TEST CASES (Part 1)
--------------------------
teleporters1 = ["3,1", "4,2", "5,10"]
teleporters2 = ["5,10", "6,22", "39,40", "40,49", "47,29"]
teleporters3 = ["6,18", "36,26", "41,21", "49,55", "54,52",
                "71,58", "74,77", "78,76", "80,73", "92,85"]

  destinations(teleporters1,  6,  0, 20) -> [1, 2, 6, 10]
  destinations(teleporters1,  6,  2, 20) -> [1, 2, 6, 7, 8, 10]
  destinations(teleporters1,  6, 18, 20) -> [19, 20]           # overshoot clamps to 20
  destinations(teleporters2,  6, 46, 100)-> [29, 48, 49, 50, 51, 52]
  destinations(teleporters2, 10,  0, 50) -> [1, 2, 3, 4, 7, 8, 9, 10, 22]
  destinations(teleporters3, 10, 95, 100)-> [96, 97, 98, 99, 100]
  destinations(teleporters3, 10, 70, 100)-> [58, 72, 73, 75, 76, 77, 79]

Note the 39->40, 40->49 case in teleporters2: landing on 39 takes you to 40,
and you STOP there. You don't follow 40->49 in the same turn.


SAMPLE TEST CASES (Part 2 - min turns to reach last_square, -1 if impossible)
-----------------------------------------------------------------------------
  min_turns(teleporters1, 6, 0, 20) -> 3    # 0 -> 10 (via 5) -> 16 -> 20
  min_turns([], 6, 0, 6)            -> 1    # roll a 6
  min_turns(["1,0","2,0"], 2, 0, 3) -> -1   # every roll sends you back to 0


APPROACH
--------
Part 1: Parse the teleporters into a dict {from: to}. For each roll r in
        1..die_sides, compute sq = min(start + r, last_square), then
        sq = teleport.get(sq, sq). Collect the results in a set.
        Time O(T + D), space O(T + D), where T = number of teleporters
        and D = die_sides.

Part 2: The board is a graph where each square links to the squares from
        Part 1. BFS from start gives the shortest number of turns. A visited
        set stops it from looping on backward teleporters.
        Time O(N * D), where N = last_square.
"""

from collections import deque


def parse_teleporters(teleporters):
    tele = {}
    for t in teleporters:
        src, dst = t.split(",")
        tele[int(src)] = int(dst)
    return tele


def destinations(teleporters, die_sides, start, last_square):
    """Part 1: sorted list of squares reachable in exactly one turn."""
    tele = parse_teleporters(teleporters)
    result = set()
    for roll in range(1, die_sides + 1):
        square = min(start + roll, last_square)  # can't overshoot the end
        square = tele.get(square, square)        # follow at most ONE teleporter
        result.add(square)
    return sorted(result)


def min_turns(teleporters, die_sides, start, last_square):
    """Part 2: minimum turns to reach last_square, or -1 if impossible (BFS)."""
    tele = parse_teleporters(teleporters)
    if start == last_square:
        return 0
    visited = {start}
    queue = deque([(start, 0)])
    while queue:
        square, turns = queue.popleft()
        for roll in range(1, die_sides + 1):
            nxt = min(square + roll, last_square)
            nxt = tele.get(nxt, nxt)
            if nxt == last_square:
                return turns + 1
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, turns + 1))
    return -1


if __name__ == "__main__":
    teleporters1 = ["3,1", "4,2", "5,10"]
    teleporters2 = ["5,10", "6,22", "39,40", "40,49", "47,29"]
    teleporters3 = ["6,18", "36,26", "41,21", "49,55", "54,52",
                    "71,58", "74,77", "78,76", "80,73", "92,85"]

    # Part 1
    assert destinations(teleporters1, 6, 0, 20) == [1, 2, 6, 10]
    assert destinations(teleporters1, 6, 2, 20) == [1, 2, 6, 7, 8, 10]
    assert destinations(teleporters1, 6, 18, 20) == [19, 20]
    assert destinations(teleporters2, 6, 46, 100) == [29, 48, 49, 50, 51, 52]
    assert destinations(teleporters2, 10, 0, 50) == [1, 2, 3, 4, 7, 8, 9, 10, 22]
    assert destinations(teleporters3, 10, 95, 100) == [96, 97, 98, 99, 100]
    assert destinations(teleporters3, 10, 70, 100) == [58, 72, 73, 75, 76, 77, 79]

    # Part 2
    assert min_turns(teleporters1, 6, 0, 20) == 3
    assert min_turns([], 6, 0, 6) == 1
    assert min_turns(["1,0", "2,0"], 2, 0, 3) == -1

    print("All test cases passed!")
