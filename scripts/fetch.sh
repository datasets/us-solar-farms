#!/bin/sh
# Download the USGS US Large-Scale Solar Photovoltaic Database (USPVDB) CSV zip into archive/raw/ (not committed).
set -eu
cd "$(dirname "$0")/.."
mkdir -p archive/raw
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" \
  -o archive/raw/uspvdb.zip https://energy.usgs.gov/uspvdb/assets/data/uspvdbCSV.zip
