#!/bin/sh
set -eu
# Usage: ./install.sh /path/to/your/repo [--force]
TARGET="${1:-.}"
python3 -m software_factory.cli init "$TARGET" ${2:-}
