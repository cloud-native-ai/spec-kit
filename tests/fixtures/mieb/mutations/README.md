# Mutation fixtures — MIEB activation verdict domain

Two candidate copies of the declared facts entry whose `verdicts` member set disagrees with the
closed verdict domain; both MUST degrade `facts-invalid` (never be accepted as a smaller or larger
verdict domain):

- `verdicts-two.yaml`: `verdicts` holds two members (`off`, `small`; missing `bounded-max`).
- `verdicts-four.yaml`: `verdicts` holds four members (`off`, `small`, `bounded-max`, `unbounded`;
  extra member `unbounded`).

Each file is a complete facts entry (`fact: mieb-activation`, `kind: mapping`) with only the
`verdicts` list mutated from the calibrated entry. To use a fixture, place it as
`shared/declarations/facts/mieb-activation.yaml` under a temporary repository root and pass that
root via `--repo`.
