#!/bin/zsh
# SPDX-License-Identifier: BSD-3-Clause

set -euo pipefail

script_directory="${0:A:h}"
project_directory="${script_directory:h}"

cd "$project_directory"

Scripts/check-python.sh

print "Controlli statici (senza Swift format né build Xcode)"

Scripts/check-repository.py
python3 -B Scripts/check-licenses-tests.py
python3 -B Scripts/check-licenses.py
Scripts/check-secrets.py
Scripts/check-github-config.py
Scripts/check-naming.py
Scripts/check-docs.py
Scripts/check-compliance.py
Scripts/check-fixtures.py
python3 Scripts/check-pdfa-tests.py
python3 Scripts/check-oracles-tests.py
python3 Scripts/check-analysis-scenarios.py --self-test
python3 -B Scripts/build-bdd-inventory.py --self-test
python3 -B Scripts/check-bdd-contracts.py --self-test
python3 -B Scripts/check-bdd.py --self-test
Scripts/check-architecture.sh
Scripts/check-localization.py
Scripts/check-failure-taxonomy.py
Scripts/check-failure-messages.py
Scripts/check-apple-baseline.py
Scripts/check-app-store-baseline.py
if [[ "$(uname -s)" == "Darwin" ]]; then
    python3 Scripts/check-xcode-project.py --self-test
else
    python3 Scripts/check-xcode-project.py --portable
fi
Scripts/check-swift-dialect.py

print "quality-static: repository, docs, compliance, failure, dialetto e baseline statiche superati"
