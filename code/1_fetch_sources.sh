#!/usr/bin/env bash
# Downloads the three public sources, pinned to the versions used here (about 0.8 GB on disk).
set -euo pipefail
mkdir -p sources && cd sources
if [ ! -f EDCS.json ]; then
  curl -sSfL -o EDCS.json "https://zenodo.org/api/records/7072337/files/EDCS_text_cleaned_2022-09-12.json/content"
fi
echo "7ee22c65f442d54ba3537955603cc0ba  EDCS.json" | md5sum -c -
pin() { # url commit dir
  [ -d "$3/.git" ] && return
  git init -q "$3" && git -C "$3" remote add origin "$1"
  git -C "$3" fetch -q --depth 1 origin "$2" && git -C "$3" checkout -q FETCH_HEAD
  echo "$3 at $(git -C "$3" rev-parse HEAD)"
}
pin https://github.com/cltk/lat_text_latin_library.git 76229acaf02efd1964ac32009408a90b6f279758 latin_library
pin https://github.com/PerseusDL/canonical-latinLit.git 64c1f4f9bd0e152c178c4bb5903b9f7a2beae3c9 perseus
