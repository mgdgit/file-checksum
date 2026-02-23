# File Checksum

A small Python CLI project that computes a file checksum using the SHA-256 algorithm and stores it in a local file. On later runs, it compares the current checksum with the saved one to detect file changes.

> [!NOTE]
> A checksum is like a digital fingerprint of a file. If the file changes, its checksum changes too.

## Requirements

- Python 3.10+ (project currently uses Python 3.13 in `venv`)

## Setup

From the project root:

```bash
python3 -m venv venv
./venv/bin/pip install -e ".[test]"
```

## Run the Project

Run as a module (recommended for `src/` layout):

```bash
./venv/bin/python -m file_checksum.main
```

Then enter the file name (not a full path), for example:

```text
test.txt
```

## Run Tests

```bash
./venv/bin/pytest -q
```

## Project Structure

```text
src/file_checksum/
  checksum.py   # Checksum logic
  main.py       # CLI entrypoint
tests/
  test_main.py  # Pytest suite
```
