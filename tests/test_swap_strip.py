from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_lstrip_rstrip_swap():
    got = muts("a = s.lstrip()\nb = s.rstrip()\n")
    assert (1, "lstrip", "rstrip") in got
    assert (2, "rstrip", "lstrip") in got
