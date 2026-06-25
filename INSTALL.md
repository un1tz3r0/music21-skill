# Installation and Build Guide

This document provides full, detailed instructions for building the `music21-skill` from source. 

## Prerequisites
To build the skill properly, you'll need standard Python utilities and the `zip` archiving utility.

For Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip zip
```

## Step 1: Generate Master Reference Document
The `music21` documentation is incredibly large and dispersed across hundreds of individual files. We use a compilation script to merge the non-generated guides into a single `reference/REFERENCE.md` file while linking out to the automatically generated API module files.

Run the builder script:
```bash
python3 build_reference.py
```
*This will output `reference/REFERENCE.md`.*

## Step 2: Precompute Semantic Embeddings
To make semantic search extremely fast and avoid reaching out to an external API (which can cause rate-limiting and latency), we precompute the vector embeddings of the entire reference documentation and cache them locally.

Run the setup script:
```bash
bash scripts/setup.sh
```
This script will:
1. Create an isolated Python virtual environment inside `.venv/`.
2. Install `sentence-transformers`, `torch`, and `numpy`.
3. Download the lightweight `all-MiniLM-L6-v2` model and cache it inside `assets/model_cache/`.
4. Generate chunked embeddings for the documentation and save them to `assets/embeddings.pkl`.

## Step 3: Package the Skill Archive
We use `.skillignore` to ensure we don't bloat the final skill archive with the virtual environment, the massive source repository, or Python cache files.

Run the packaging script:
```bash
bash package-skill.sh
```
This uses a dynamically evaluated `find` command pipe that zips up the necessary files (the scripts, the `assets` folder with the cached model and embeddings, and the references) into a self-contained `music21.skill` archive.

## Step 4: Installation
Load the resulting `music21.skill` file into your agent environment (e.g. Claude Code, Antigravity, or any agent matching the Agent Skills specification). The agent will seamlessly read `SKILL.md` and use the provided `semantic_search.py` script as a native tool!
