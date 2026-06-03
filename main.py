# main.py
# AnimaWorks - Digital Anima Framework
# Copyright (C) 2026 AnimaWorks Authors
# SPDX-License-Identifier: Apache-2.0

from __future__ import annotations

import sys

from cli import cli_main

if __name__ == "__main__":
    # Propagate the CLI's exit code to the shell so that callers and CI
    # pipelines can reliably detect failures.  ``cli_main`` may return an
    # integer status code (or ``None`` for success); ``sys.exit`` accepts
    # both, treating ``None`` as exit code 0.
    sys.exit(cli_main())
