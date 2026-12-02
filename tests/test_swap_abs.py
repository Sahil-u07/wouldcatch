from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_abs_is_dropped():
    got = muts("gap = abs(a - b)\n")
    assert (1, "abs(a - b)", "(a - b)") in got
