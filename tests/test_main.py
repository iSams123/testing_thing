"""Tests for the main module."""

from testing.main import main


def test_main(capsys):
    """Test that main runs without error."""
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello from Testing!\n"
