# Workflow ISA Compiler

A static checker for typed workflow graphs. ISA stands for instruction set architecture. The compiler validates graph reachability, declared inputs and outputs, type compatibility, and required declarations for effect-bearing steps. It does not execute a graph, authorize an action, or call an external service.

## Quick start

Python 3.11 or later is required. From a shell with Git and Python:

```sh
git clone https://github.com/rrglab/workflow-isa-compiler.git
cd workflow-isa-compiler
python3 -m venv .venv
.venv/bin/python -m pip install '.[test]'
.venv/bin/python -m pytest -q
```

The test suite includes a compiling graph and rejected graphs with invalid types, unreachable nodes, or missing declarations. No credentials or private kernel are required. See [AGENTS.md](AGENTS.md) for agent instructions and [LICENSE](LICENSE) for prospective RSAL 1.0 terms.

## Scope

Use `compile_graph` with a `WorkflowGraph` to validate the graph before any separate execution system sees it. A successful compilation is not an execution result, a permission, or a security certification.

## Licensing (prospective)
[RSAL 1.0](LICENSE): up to two commercial human users free; from the third a commercial license is required for RSAL-covered material. AI agents do not count. Prior Apache-2.0 grants and third-party terms remain valid. [Paid subscriptions](https://github.com/rrglab/rrglab/blob/main/COMMERCIAL-SUBSCRIPTION-POLICY.txt).
