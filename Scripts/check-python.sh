#!/bin/zsh
# SPDX-License-Identifier: BSD-3-Clause

set -euo pipefail

if ! command -v python3 >/dev/null 2>&1; then
    print -u2 "Python 3.10 o successivo richiesto come python3 nel PATH."
    exit 1
fi

# Keep the probe compatible with older interpreters so failure remains readable.
if ! python3 -c 'import sys; raise SystemExit(sys.version_info < (3, 10))'; then
    print -u2 "Python 3.10 o successivo richiesto come python3 nel PATH; selezionare un interprete compatibile."
    exit 1
fi
