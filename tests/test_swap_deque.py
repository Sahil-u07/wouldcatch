from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_deque_left_end_becomes_right_end():
    got = muts("q.appendleft(x)\ny = q.popleft()\n")
    assert (1, "appendleft", "append") in got
    assert (2, "popleft", "pop") in got
