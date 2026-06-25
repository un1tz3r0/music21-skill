# music21-skill

`music21-skill` is an agent skill configured to interact with the expansive `music21` documentation. It allows AI agents to rapidly execute keyword and true vector-based semantic searches against the entire `music21` reference locally, without relying on external network requests!

## Quickstart

You have two options to get started: build the skill from scratch, or download the pre-packaged skill directly.

### Option 1: Download Pre-built Skill
1. Head over to the **Releases** page of this repository.
2. Download the pre-built `music21.skill` file.
3. Install the `.skill` file into your agent environment.

### Option 2: Build from Source (Ubuntu)
If you wish to build the skill yourself, follow these quick steps (see `INSTALL.md` for complete details).

1. **Install System Dependencies**
   ```bash
   sudo apt-get update && sudo apt-get install -y python3 python3-venv python3-pip zip
   ```
2. **Generate the Master Reference Document**
   ```bash
   python3 build_reference.py
   ```
3. **Download Model & Precompute Embeddings**
   ```bash
   bash scripts/setup.sh
   ```
4. **Package the Skill**
   ```bash
   bash package-skill.sh
   ```
   You will now have a `music21.skill` file ready to be loaded into your agent!

---
*For full build instructions, please refer to [INSTALL.md](INSTALL.md).*
