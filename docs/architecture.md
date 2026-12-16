# Architecture

The CLI is split into focused modules in `src/hf_autodownloader/`:

| Module | Responsibility |
| --- | --- |
| `src/hf_autodownloader/main.py` | Parses arguments and coordinates prompts, API calls, confirmation, and downloads. |
| `src/hf_autodownloader/api.py` | Lists model repository files and sizes; validates paths and wraps `hf_hub_download`. |
| `src/hf_autodownloader/tui.py` | Handles Questionary prompts, paginated checkboxes, size summaries, and confirmation. |
| `src/hf_autodownloader/downloader.py` | Connects Hub transfer progress to Rich bars, speed, and ETA displays. |

Runtime dependencies are declared in `pyproject.toml`. Developer tooling has separate files: `requirements-lint.txt` for Ruff and `requirements-docs.txt` for MkDocs.

## Development commands

From a repository checkout, set up an editable install and run the checks:

```bash
make setup
source venv/bin/activate
python -m pip install -r requirements-lint.txt -r requirements-docs.txt
ruff check .
ruff format --check .
python -m unittest discover -s tests
mkdocs build --strict
```

The offline regression suite uses the Python standard library. Smoke checks such as `hf-autodownloader --help` and `python -m compileall src/hf_autodownloader` do not contact Hugging Face. Avoid invoking real downloads as a routine check.
