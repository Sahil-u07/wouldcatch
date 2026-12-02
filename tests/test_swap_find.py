from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_find_index_swap():
    got = muts("a = s.find(c)\nb = s.index(c)\n")
    assert (1, "find", "rfind") in got
    assert (2, "index", "rindex") in got
