import pytest

pytest.importorskip("tree_sitter")
pytest.importorskip("tree_sitter_javascript")
pytest.importorskip("tree_sitter_typescript")

from wouldcatch.mutate_js import find_mutants  # noqa: E402


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.js", src, lines)}


def test_find_find_last_swap():
    got = muts("const a = xs.find(f);\nconst b = xs.findIndex(f);\n")
    assert (1, "find", "findLast") in got
    assert (2, "findIndex", "findLastIndex") in got
