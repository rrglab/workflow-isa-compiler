# Agent entry point

Read [README.md](README.md). This repository contains the static compiler and test fixtures, not an execution engine.

Use Python 3.11 or later. Follow the README to create an isolated environment, install the test extra, and run the full suite. For a minimal starting graph, see `test_valid_graph_compiles` in [tests/compiler/test_compiler.py](tests/compiler/test_compiler.py).

Report the exact revision, test results and skips. Never translate successful compilation into permission to execute or a claim that an external action occurred. Do not add a runtime, external credentials, or private VALO dependencies to a compiler-only change.
