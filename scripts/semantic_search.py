#!/bin/bash
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_PYTHON="$SKILL_DIR/.venv/bin/python"

if [ ! -f "$VENV_PYTHON" ]; then
    echo "Error: Virtual environment not found."
    echo "Please run 'bash scripts/setup.sh' first to install dependencies and precompute embeddings."
    exit 1
fi

exec "$VENV_PYTHON" "$SKILL_DIR/scripts/semantic_search_impl.py" "$@"
