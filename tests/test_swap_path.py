from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_basename_dirname_swap():
    got = muts("a = os.path.basename(p)\nb = os.path.dirname(p)\n")
    assert (1, "basename", "dirname") in got
    assert (2, "dirname", "basename") in got
