#!/bin/bash
# Gets the installers that belong to release/porter.json and checks them. Prints the version.
#   release/get.sh WORK-FOLDER     puts the installers in WORK-FOLDER/files and the text for the release page in WORK-FOLDER/notes.md
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(python3 -c 'import json; print(json.loads(json.load(open("release/porter.json"))["release"])["version"])')
[[ $version =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || { echo "The version is not a version." >&2; exit 1; }
git fetch -q --depth 1 origin "refs/heads/files-$version"
mkdir "$1/files"
git archive FETCH_HEAD | tar -x -C "$1/files"
python3 release/check.py "$1/files" "$1/notes.md"
