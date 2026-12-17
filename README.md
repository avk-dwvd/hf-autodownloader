# hf-autodownloader

An interactive command-line tool for choosing files from a Hugging Face Hub repository and downloading them into a local repository folder.

## Installation

Requires Python 3.10 or newer. Install from PyPI, preferably in a virtual environment:

```bash
pip install hf-autodownloader
```

For example, to create and activate a virtual environment first, run
`python3 -m venv venv` and `source venv/bin/activate` on macOS or Linux.

## Usage

```bash
hf-autodownloader [repo_id]
```

Pass a model repository ID such as `openai-community/gpt2`, or omit it to enter one interactively. The tool prompts for a parent directory and destination folder name, lets you choose files from a paginated list, summarizes the selection, and asks for confirmation before downloading. Files are placed under `<parent>/<owner>_<repository>` by default, preserving their paths inside that directory. For example, `meta-llama/Llama-3-8B` is stored in a `meta-llama_Llama-3-8B` folder.

Optional arguments can supply the repository, parent directory, destination folder name, and revision:

```bash
hf-autodownloader openai-community/gpt2 --parent-dir ~/Downloads --output-name gpt2 --revision main
```

Use `hf-autodownloader --help` to see all options. Downloads start only after you confirm the file summary. Press Ctrl+C to stop; files already completed remain in place.

Private or gated repositories require an available Hugging Face token (for example, one configured with `hf auth login`). No files are downloaded until the final confirmation is accepted.

## Project layout

- `src/hf_autodownloader/main.py` parses arguments and coordinates the workflow.
- `src/hf_autodownloader/api.py` lists repository files and metadata and wraps `hf_hub_download`.
- `src/hf_autodownloader/tui.py` contains the Questionary prompts and paginated file selection.
- `src/hf_autodownloader/downloader.py` coordinates downloads and adapts Hub transfer updates to Rich progress bars.

## Development

For an editable development install, clone the repository and run `make setup`, then activate the virtual environment with `source venv/bin/activate`. See the [contributing guide](https://github.com/avk-dwvd/hf-autodownloader/blob/main/docs/contributing.md) for checks and documentation work.

## Development history

Each project component was committed as a separate milestone: project setup, Hub API access, the interactive TUI, Rich transfer progress, and CLI integration. Review those commits with:

```bash
git log --oneline
git status
```

Runtime dependencies are declared in `pyproject.toml`.

## License

hf-autodownloader is licensed under the [MIT License](https://github.com/avk-dwvd/hf-autodownloader/blob/main/LICENSE.md).

You are free to use, modify, redistribute, and commercially use this software, provided that the original copyright and license notice are preserved.

Copyright © 2026 [avk-dwvd](https://github.com/avk-dwvd).

<img width="120" height="120" alt="AVKAvatar" src="https://github.com/user-attachments/assets/49e2d072-c322-42e1-ba2f-fc36fe8724c4" />

