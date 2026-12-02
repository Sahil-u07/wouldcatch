import pytest

pytest.importorskip("tree_sitter")
pytest.importorskip("tree_sitter_javascript")
pytest.importorskip("tree_sitter_typescript")

from wouldcatch.mutate_js import find_mutants  # noqa: E402


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.js", src, lines)}


def test_reduce_reduce_right_swap():
    got = muts("const a = xs.reduce(f, 0);\nconst b = xs.reduceRight(f, 0);\n")
    assert (1, "reduce", "reduceRight") in got
    assert (2, "reduceRight", "reduce") in got
