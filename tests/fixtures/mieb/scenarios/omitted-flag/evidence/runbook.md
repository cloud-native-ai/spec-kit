# Deployment Runbook (fixture evidence)

Every deployment command MUST pass the `--namespace <name>` flag.
Omitting `--namespace` targets the wrong namespace and fails the release checklist.
