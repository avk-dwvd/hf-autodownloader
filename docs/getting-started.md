# Getting started

## Requirements

Use Python 3.10 or newer. For private or gated repositories, configure a Hugging Face token with `hf auth login` before running the tool.

## Install

Install the published package from PyPI:

```bash
pip install hf-autodownloader
```

A virtual environment is recommended. On macOS or Linux, create and activate one
before installing with `python3 -m venv venv` and `source venv/bin/activate`.
For an editable install from a checkout, see the [contributing guide](contributing.md).

## Run

Start with interactive repository entry:

```bash
hf-autodownloader
```

Or provide the repository ID and optional parent directory and revision:

```bash
hf-autodownloader openai-community/gpt2 --parent-dir ~/Downloads \
  --output-name gpt2-experiment --revision main
```

Use `hf-autodownloader --help` to see all options. When the parent directory is omitted, the CLI prompts for it and defaults to the current directory. Unless `--output-name` is supplied, the CLI prompts for the destination folder name and pre-fills the default `<owner>_<repo-name>` value. Supplying `--output-name` skips that prompt. The file chooser shows repository paths and available sizes in pages. Confirm the summary to begin downloading; declining confirmation exits without downloading.
