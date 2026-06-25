---
name: music21-skill
description: Provides an overview of the music21 documentation and scripts to search for keywords or semantic queries across the music21 reference. Use this skill when asked to help with music21 code or documentation.
compatibility: Requires python3 and grep.
allowed-tools: Bash(grep:*) Bash(python3:*) Bash(./scripts/search.sh) Bash(./scripts/semantic_search.py) Bash(./scripts/setup.sh) Read grep_search view_file list_dir run_command
---

# music21-skill

This skill helps you navigate and understand the `music21` documentation. 
The `music21` library documentation is quite extensive, so we have organized it to make it easier for you to find information.

## Master Reference Document
A master reference document has been created for your convenience at `reference/REFERENCE.md`. It combines most of the non-generated documentation files (such as the User's Guide, About, Installing, and Developer Reference) into one large document. 

At the bottom of `reference/REFERENCE.md`, you will find links to all the generated API module documentation (the `moduleReference` files). You can refer to this master document without having to follow too many levels of links to get the bulk of the information. 

You can use the `view_file` tool to read `reference/REFERENCE.md` when you need conceptual understanding or step-by-step guides.

## Helper Scripts
We have provided helper scripts in the `scripts/` directory to help you search the documentation:

> [!IMPORTANT]
> **First Run Setup:** Before using the semantic search for the first time, you MUST run `bash scripts/setup.sh`. This script will install the required dependency packages (`sentence-transformers`) in a local virtual environment (`.venv`) and precompute the documentation embeddings into the `assets/` folder to make future semantic searches extremely fast and entirely self-contained.

- `scripts/search.sh <keyword>`: Uses `grep` to perform a keyword search across the documentation.
- `scripts/semantic_search.py <query>`: Performs a true vector-based semantic search across the documentation. It uses the precomputed embeddings and local model from the `assets/` directory.

## How to proceed
When the user asks a question about `music21`:
1. Use the `grep_search` tool or run `scripts/search.sh` / `scripts/semantic_search.py` to find keywords in the `reference/` directory.
2. Read the relevant parts of `reference/REFERENCE.md` or specific generated files in `reference/moduleReference/`.
3. Synthesize the answer for the user based on the documentation.
