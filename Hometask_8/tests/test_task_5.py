from importlib import import_module

import pytest


Solution = import_module("Hometask_8.№5").Solution


@pytest.mark.parametrize(("text", "expected"), [
    ("", True),
    ("()", True),
    ("()[]{}", True),
    ("(())", True),
    ("([]{})", True),
    (")(", False),
    ("(", False),
    (")", False),
    ("(()", False),
    ("())", False),
    ("([)]", False),
    ("{[()]}", True),
])
def test_is_valid_parentheses(text, expected):
    assert Solution().isValid(text) is expected
