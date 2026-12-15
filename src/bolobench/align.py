"""Word alignment between a reference transcript and a model output.

Kinds match what the demo colours: equal, substitute for a swapped
word, delete for a missing word and insert for an extra word.
Ties break in a fixed order: equal first, then delete, then insert,
then substitute. A missing word plus an extra word therefore reads as
delete plus insert instead of two swaps when both cost the same, which
is clearer in the demo. The same pair always gives the same alignment.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AlignmentOp:
    kind: str
    reference: str | None
    hypothesis: str | None


def align_words(reference: list[str], hypothesis: list[str]) -> list[AlignmentOp]:
    rows = len(reference) + 1
    cols = len(hypothesis) + 1
    cost = [[0] * cols for _ in range(rows)]
    for i in range(1, rows):
        cost[i][0] = i
    for j in range(1, cols):
        cost[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            swap = cost[i - 1][j - 1] + (reference[i - 1] != hypothesis[j - 1])
            cost[i][j] = min(swap, cost[i - 1][j] + 1, cost[i][j - 1] + 1)

    ops: list[AlignmentOp] = []
    i, j = len(reference), len(hypothesis)
    while i > 0 or j > 0:
        if i > 0 and j > 0 and reference[i - 1] == hypothesis[j - 1]:
            if cost[i][j] == cost[i - 1][j - 1]:
                ops.append(AlignmentOp("equal", reference[i - 1], hypothesis[j - 1]))
                i -= 1
                j -= 1
                continue
        if i > 0 and cost[i][j] == cost[i - 1][j] + 1:
            ops.append(AlignmentOp("delete", reference[i - 1], None))
            i -= 1
            continue
        if j > 0 and cost[i][j] == cost[i][j - 1] + 1:
            ops.append(AlignmentOp("insert", None, hypothesis[j - 1]))
            j -= 1
            continue
        ops.append(
            AlignmentOp("substitute", reference[i - 1], hypothesis[j - 1])
        )
        i -= 1
        j -= 1
    ops.reverse()
    return ops
