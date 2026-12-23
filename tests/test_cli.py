# this_file: tests/test_cli.py
"""CLI tests for twat-labs."""

import subprocess
import sys
from collections.abc import Callable

import pytest

import twat_labs
from twat_labs import __main__ as cli


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        (["version", "--verbose=false"], twat_labs.__version__),
        (["info"], "twat-labs"),
        (["experiments"], None),
        (["--help"], "SYNOPSIS"),
        (["info", "--help"], "SYNOPSIS"),
        (["experiments", "--help"], "SYNOPSIS"),
    ],
)
def test_module(args: list[str], expected: str | None) -> None:
    result = subprocess.run([sys.executable, "-m", "twat_labs", *args], capture_output=True, text=True, check=True)
    assert result.stdout.strip()
    if expected:
        assert expected in result.stdout
    if args[0] == "version":
        assert "." in result.stdout


@pytest.mark.parametrize("main", [cli.main, twat_labs.main])
def test_arguments(main: Callable[[], None], monkeypatch: pytest.MonkeyPatch) -> None:
    def probe(path: str, *, flag: bool = True) -> None:
        calls.append((path, flag))

    calls: list[tuple[str, bool]] = []
    monkeypatch.setitem(cli.COMMANDS, "probe", probe)
    args = ["twat-labs", "probe", "2024_01", "--flag=false"]
    monkeypatch.setattr(sys, "argv", [*args, "--help"])
    main()
    assert not calls
    monkeypatch.setattr(sys, "argv", [*args, "--unknown"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 2
    assert not calls
    monkeypatch.setattr(sys, "argv", args)
    main()
    assert calls == [("2024_01", False)]


@pytest.mark.parametrize("verb", ["version", "info", "experiments"])
@pytest.mark.parametrize("option", ["--unknown", "--help"])
def test_shortcuts_validate_before_calling(verb: str, option: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(cli, f"_{verb}", lambda: pytest.fail("command ran"))
    monkeypatch.setattr(sys, "argv", [f"twat-labs-{verb}", option])
    command = getattr(cli, f"cmd_{verb}")
    if option == "--help":
        command()
    else:
        with pytest.raises(SystemExit) as exc:
            command()
        assert exc.value.code == 2
