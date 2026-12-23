# this_file: tests/test_twat_labs.py
"""Test suite for twat_labs."""

import twat_labs


def test_version() -> None:
    """Verify package exposes version."""
    assert twat_labs.__version__
