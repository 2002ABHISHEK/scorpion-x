#!/usr/bin/env bash
# Create a private Python virtual environment. No sudo or system changes.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
command -v python3 >/dev/null || { echo "Install python3 and python3-venv first."; exit 1; }
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
printf '\n[+] Python dependencies ready. Launch: bash run.sh\n'
