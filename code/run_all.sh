#!/usr/bin/env bash
# One run from an empty folder: needs bash, git, curl, md5sum, Python 3.12+. About 0.8 GB on disk; run time see README.
set -euo pipefail
export PYTHONUNBUFFERED=1
cd "$(dirname "$0")"
python3 -m venv .venv && . .venv/bin/activate && pip -q install -r requirements.txt
mkdir -p ../data work
bash 1_fetch_sources.sh
python 2_build_verse_corpus.py
python 3_control.py
python 4_wider_window.py
python 5_shuffle_control.py
echo "DONE: compare with expected_output.txt"
