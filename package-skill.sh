#!/bin/bash

# Start building the find command
FIND_CMD="find ."

# Read .skillignore and build exclusion arguments
while IFS= read -r pattern || [[ -n "$pattern" ]]; do
    # Skip empty lines and comments
    if [[ -z "$pattern" ]] || [[ "$pattern" == \#* ]]; then
        continue
    fi
    
    # Remove any trailing slashes to normalize
    pattern="${pattern%/}"
    
    # Exclude files or directories matching the pattern
    FIND_CMD+=" -not -path \"*/$pattern\" -not -path \"*/$pattern/*\""
done < .skillignore

# Also exclude the output archive itself to prevent recursive inclusion
FIND_CMD+=" -not -path \"*/music21.skill\""

# We only want to pipe files to zip
FIND_CMD+=" -type f"

echo "Gathering files and creating music21.skill archive..."

# Evaluate the find command and pipe the output to Python's zipfile module
eval "$FIND_CMD" | python3 -c "import sys, zipfile; z = zipfile.ZipFile('music21.skill', 'w', zipfile.ZIP_DEFLATED); [z.write(f.strip()) for f in sys.stdin if f.strip() and f.strip() != 'music21.skill']; z.close()"

echo "Packaging complete!"
