"""Tests that the smoke_test module imports and has the expected functions."""

import importlib


def test_smoke_module_imports():
    """smoke_test.py should be importable."""
    mod = importlib.import_module("scripts.smoke_test")
    assert hasattr(mod, "check_health")
    assert hasattr(mod, "check_create_course")
    assert hasattr(mod, "check_create_task")
    assert hasattr(mod, "check_week")
    assert hasattr(mod, "check_warnings")
    assert hasattr(mod, "smoke_test")
