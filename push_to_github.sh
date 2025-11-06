#!/bin/bash

# Variables
REPO="R4iga/X1Z"
BRANCH="main"
FILE_PATH="generated_files/generated_code.py"
CODEX_SCRIPT="codex_assistant.py"

# Generate code using Codex
python $CODEX_SCRIPT > $FILE_PATH

# Add, commit, and push
git add $FILE_PATH
git commit -m "Auto commit from Termux"
git push origin $BRANCH
