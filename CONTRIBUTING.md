# Contributing to Network Infrastructure Lab

Start with [README.md](README.md), the [architecture](docs/architecture.md) and the [lab guide](docs/lab-guide.md). Open a focused issue or pull request with the affected workflow, a reproducible example and the expected result.

## Review the workflow

Start with a working path. Follow the DHCP exchange, then compare the trace with a route failure. Inspect the last successful hop.

A valid local lease can coexist with an unreachable remote service. Verify the route decision before and after the alternative path is selected.

[Compare the capture and its source revision](docs/case-study/README.md).

## Validation before review

Use Python 3.12 and Node 22 where applicable; PowerShell 7 for PowerShell tests. Run the repository's existing checks from its root:

```sh
python -m unittest -v
node --test studio.test.cjs advanced.test.cjs
```

Report the exact commands, platform and actual outcomes. Check the full [CI workflow](.github/workflows/checks.yml), which includes additional platform and browser coverage. Do not imply all checks passed if you ran a subset.

## Scope and data

Use the offline topology and generated captures; do not add traffic or packet captures from unauthorized networks.

Keep public demo behavior intact, document changes to expected results, and state limitations. Do not change license terms or add third-party datasets without permission and provenance.
