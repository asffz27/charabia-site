#!/bin/sh
# Reconstruit tout le site dans dist/ : pages principales, parcours d'attestation, formation des bénévoles.
set -e
cd "$(dirname "$0")"
SHEETS_URL="https://script.google.com/macros/s/AKfycbxXlmcUTrmXg_m8rfo3tNYyr-OBqShJcyUZZvS1Q1JsaBY6WO522UurdEC4buMPSEHh0w/exec"
(cd src && python3 build.py)
(cd sources/parcours && python3 build.py "$SHEETS_URL" && cp parcours.html ../../dist/parcours.html && rm parcours.html)
sh sources/benevoles/build.sh
echo "Site reconstruit dans dist/"
