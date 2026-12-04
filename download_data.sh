#!/usr/bin/env bash
# Download the three public input files into data/
set -e
mkdir -p data
curl -sSL -o data/enterprise-attack-16.1.json \
  "https://raw.githubusercontent.com/mitre/cti/ATT%26CK-v16.1/enterprise-attack/enterprise-attack.json"
curl -sSL -o data/NIST_SP-800-53_rev5_catalog.json \
  "https://raw.githubusercontent.com/usnistgov/oscal-content/main/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json"
curl -sSL -o data/nist_800_53-rev5_attack-16.1-enterprise.json \
  "https://raw.githubusercontent.com/center-for-threat-informed-defense/mappings-explorer/main/mappings/nist_800_53/attack-16.1/nist_800_53-rev5/enterprise/nist_800_53-rev5_attack-16.1-enterprise.json"
ls -la data
