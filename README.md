# Git-to-Context: Workflow Scripts

> *Turn any Git repository into an LLM-ready Markdown context with a single command.*

A set of automated tools to manage file packing, dependency setup, and context generation for LLM analysis (e.g., NotebookLM, GPT).

## Requirements

* **Python 3+**
* **Make** (Standard on macOS/Linux)
* **Git** (Required: scripts use `git ls-files` to identify source files)

## Setup

### 1. Initialize Git (if not already done)

The scripts only process files tracked by Git to respect your `.gitignore`.

```bash
git init
git add .
```

### 2. Configure

Copy the example config and edit it to match your folder structure.

```bash
cp config.env.example config.env
```

## Configuration (`config.env`)

| Variable | Description |
| :--- | :--- |
| `TARGET_DIR` | The folder containing your source code (e.g., `sources/app`). |
| `PROJECT_NAME` | Prefix used for output filenames. |
| `OUTPUT_DIR` | Directory where generated files (zips, diffs, context) are stored. |
| `PYTHON_CMD` | Python interpreter command (e.g., `python`, `python3`, `venv/bin/python`). |

## Usage

Run these commands from the project root:

| Command | Description |
| :--- | :--- |
| `make cat` | Concatenates all tracked source files into a single file (optimized for LLMs). |
| `make pack` | Compresses all tracked source files into a timestamped ZIP archive. |
| `make diff` | Exports current **staged** Git changes to a text file for review. |
| `make setup` | Installs dependencies from `requirements.txt` found in `TARGET_DIR`. |
| `make clean` | Removes the `OUTPUT_DIR` and temporary files. |

## Notes

* **File Selection:** The scripts automatically ignore files listed in your `.gitignore` and hidden files/directories (like `.git` or `__pycache__`).
* **LLM Context:** The output of `make cat` includes a directory tree and XML wrappers to help AI tools understand your project structure.
