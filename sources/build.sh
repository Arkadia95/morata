#!/bin/sh
set -eu
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1797290000}"
cd "$(dirname "$0")"
mkdir -p ../fonts/ttf ../fonts/otf

fontmake -u Morata-Regular.ufoz -o ttf --output-path ../fonts/ttf/Morata-Regular.ttf --overlaps-backend pathops --filter DecomposeTransformedComponentsFilter
fontmake -u Morata-Regular.ufoz -o otf --output-path ../fonts/otf/Morata-Regular.otf --overlaps-backend pathops --filter DecomposeTransformedComponentsFilter
python fix-unhinted.py ../fonts/ttf/Morata-Regular.ttf
