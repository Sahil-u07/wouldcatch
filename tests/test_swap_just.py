from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_ljust_rjust_swap():
    got = muts("a = s.ljust(10)\nb = s.rjust(10)\n")
    assert (1, "ljust", "rjust") in got
    assert (2, "rjust", "ljust") in got
