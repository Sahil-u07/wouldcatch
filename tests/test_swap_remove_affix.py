from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_removeprefix_removesuffix_swap():
    got = muts("a = s.removeprefix(p)\nb = s.removesuffix(p)\n")
    assert (1, "removeprefix", "removesuffix") in got
    assert (2, "removesuffix", "removeprefix") in got
