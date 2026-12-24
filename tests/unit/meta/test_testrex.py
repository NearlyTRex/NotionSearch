"""The meta suite: test layout, code quality and design rules, from pytest-testrex."""

from pytest_testrex import suite


class TestRex(suite.TestRex):
    """The suite's own rules, over the app and its tests."""
