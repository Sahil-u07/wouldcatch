from wouldcatch.mutate import find_mutants


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.py", src, lines)}


def test_partition_swap():
    got = muts("a = s.partition(c)\nb = s.rpartition(c)\n")
    assert (1, "partition", "rpartition") in got
    assert (2, "rpartition", "partition") in got
