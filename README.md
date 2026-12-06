# Simple File Tree

Print a readable directory tree for quick project inspection. Common generated and dependency folders are skipped by default.

## Usage

```bash
python main.py .
python main.py ./src --max-depth 2
python main.py . --ignore .cache,build
```

Directories are listed before files and sorted alphabetically. The root is always shown; `--max-depth 0` shows only that root.

Requires Python 3.9+. Licensed under MIT.
