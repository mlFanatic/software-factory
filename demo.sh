#!/bin/sh
set -eu
TMP=$(mktemp -d)
cp -r examples/sample-repo/. "$TMP/"
python3 -m software_factory.cli init "$TMP"
cd "$TMP" && git init -q && git config user.email demo@example.com && git config user.name Demo && git add -A && git commit -qm baseline
python3 factory/roster.py
python3 factory/decompose.py factory/end-states/example-plan.json
python3 factory/generate_tickets.py
python3 factory/verify.py --ticket factory/tickets/example.json --skip-pytest
echo "Demo factory installed at $TMP/factory"
