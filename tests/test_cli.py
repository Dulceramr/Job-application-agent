"""Phase 0 smoke tests: the package exists and the CLI entry point behaves."""

import jobagent
from jobagent.__main__ import main


def test_package_has_version():
    assert jobagent.__version__ == "0.1.0"


def test_cli_without_arguments_prints_usage_and_returns_2(capsys):
    exit_code = main([])

    assert exit_code == 2
    assert "usage" in capsys.readouterr().err.lower()
