from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_bisect_left_right_swap():
    got = muts("i = bisect.bisect_left(xs, x)\nj = bisect.bisect_right(xs, x)\n")
    assert (1, "bisect_left", "bisect_right") in got
    assert (2, "bisect_right", "bisect_left") in got
