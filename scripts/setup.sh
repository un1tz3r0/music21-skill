#!/bin/bash
SKILL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_DIR="$SKILL_DIR/.venv"

if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
fi

echo "Activating virtual environment..."
source "$VENV_DIR/bin/activate"

echo "Installing dependencies..."
pip install --upgrade pip
pip install sentence-transformers numpy torch

echo "Precomputing embeddings..."
"$VENV_DIR/bin/python3" "$SKILL_DIR/scripts/precompute_embeddings.py"

echo "Setup complete. The skill is now ready to use semantic search."
