---
this_file: README.md
---

# twat-labs

Experimental sandbox plugin for the [twat](https://pypi.org/project/twat/) ecosystem:
a place for features under evaluation before they move into `twat` or a `twat-*` package.
It currently ships the plugin skeleton and no experiment modules.

Requires Python 3.12 or newer and `twat>=3.0.0`.

## Installation

```bash
pip install twat-labs
```

## Command line

```bash
twat-labs version       # print the installed version
twat-labs info          # package name, version and description
twat-labs experiments   # list experiment modules in the package
twat labs experiments   # the same, through the twat dispatcher
```

`twat-labs-version`, `twat-labs-info` and `twat-labs-experiments` are standalone
commands. Try `python -m twat_labs info --help` for help without running `info`.
Use full option names such as `--verbose` or `--verbose=false`.

## Python

```python
import twat_labs

print(twat_labs.__version__)
```

## Adding an experiment

Add a public module (not starting with `_`) under `src/twat_labs/`.
`twat-labs experiments` lists it with the first line of its docstring.

## Development

```bash
uvx hatch test
uvx ruff check src tests
uvx ruff format --check src tests
```

## License

MIT, see [LICENSE](LICENSE).
