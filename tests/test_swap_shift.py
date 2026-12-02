from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_shift_swap():
    got = muts("a = x << 2\nb = x >> 2\n")
    assert (1, "<<", ">>") in got
    assert (2, ">>", "<<") in got
