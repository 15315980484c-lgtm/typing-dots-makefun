"""Tests for the typing-dots one-liner entry."""

import importlib.util
import pathlib

spec = importlib.util.spec_from_file_location(
    "main", pathlib.Path(__file__).with_name("main.py")
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_one_line_within_limit():
    assert "\n" not in mod.LINE
    assert len(mod.LINE) <= 140


def test_target_length():
    assert 115 <= len(mod.LINE) <= 135, len(mod.LINE)


def test_personal_detail_and_scene():
    assert "dots" in mod.LINE
    assert "my ex" in mod.LINE


if __name__ == "__main__":
    test_one_line_within_limit()
    test_target_length()
    test_personal_detail_and_scene()
    print(f"OK: {len(mod.LINE)} chars")
    print(mod.LINE)
