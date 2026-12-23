#!/bin/sh
set -eu
cd "$(dirname "$0")/../notes/000001-urn/lean"
lean --version
lean Cutoff.lean
