import pytest

pytest.importorskip("tree_sitter")
pytest.importorskip("tree_sitter_javascript")
pytest.importorskip("tree_sitter_typescript")

from wouldcatch.mutate_js import find_mutants  # noqa: E402


def muts(src):
    lines = set(range(1, src.count("\n") + 2))
    return {(m.line, m.original.strip(), m.replacement.strip()) for m in find_mutants("x.js", src, lines)}


def test_shift_swap():
    got = muts("const a = x << 2;\nconst b = x >> 2;\n")
    assert (1, "<<", ">>") in got
    assert (2, ">>", "<<") in got
