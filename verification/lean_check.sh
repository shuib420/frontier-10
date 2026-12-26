#!/bin/sh
set -eu
exec python3 -IS "$(dirname "$0")/reproduce.py" --lean-only
