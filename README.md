# Paper 1A H2 Ablation Harness

A reproducible Docker/Python harness for the controlled single-mechanism
independence experiment specified in Section 9 of:

> *Security Triad: Interface, Execution Pathway and Authority as the
> Structural Conditions of Cyber-Mediated Operation* (Paper 1A)

The experiment tests H2 (Section 4.3): that each of the three structural
conditions can be removed from one fixed mechanism, by an ordinary control,
while the other two are independently verified unchanged.

| Test | Kind | Intervention (Paper 1A intervention table) | Predicted post (I, X, A, O) |
|------|------|--------------------------------------------|-----------------------------|
| H2-I | structural denial | admission denied for the source (segmentation) | (0, 1, 1, 0) |
| H2-X | structural denial | route from admission to worker disabled (patching, disabling functionality) | (1, 0, 1, 0) |
| H2-A | structural denial | write control over the protected state withdrawn (least authority) | (1, 1, 0, 0) |
| H2-P | processing interdiction | content rule in the worker refuses the write; nothing structural changes | (1, 1, 1, 0) |
| H2-N | null intervention | log verbosity changed; nothing relevant changes | (1, 1, 1, 1) |

H2-P puts Eq. (6) of the paper at risk: a model whose third condition were
the ability to execute would have to record a condition absent here. H2-N
bounds the classifier from the other side (no false structural change).
Every run ends with a restoration phase predicted (1, 1, 1, 1) with the
operation returning, which shows the intervention was the cause.

Baseline prediction for every test is (1, 1, 1, 1).

## Lineage

This harness is derived from experiment I-1 of the H4 Ablation Harness,
which accompanies the companion manuscript on relational extension (Paper 1B):

> H4 Ablation Harness, v1.0.0. https://doi.org/10.5281/zenodo.22711457

I-1's receiver, admission relation, X marker and Authority probe are kept.
Two further ablations are added on the same receiver so that all three
dissociated states of Paper 1A Section 4.3 are produced on one mechanism,
and the X marker now records in memory so that the route can be verified
present while write control is withheld. There is one mechanism, one source
as the input's origin, no relation classification and no governance
assignment: this is the node-level experiment, not the relational one.

## Release status

| Release | Contents | DOI |
|---------|----------|-----|
| v0.1.0 | pilot harness: three denials and the sham | 10.5281/zenodo.23619210 |
| v0.2.0 | pre-registration: manifests, predictions and harness frozen before the reported batch | 10.5281/zenodo.23619296 |
| v1.0.0 | results: the reported Docker batch with every run's evidence | 10.5281/zenodo.23619886 |
| v1.0.1 | this release: reproduction instructions and a checker; no frozen file or result changed | see Zenodo |
| All versions | | 10.5281/zenodo.23619209 |

Reported batch (24 October 2026): 25 of 25 PASS, 25 of 25 restorations,
6 of 6 sham FAIL as expected. See `RESULTS.md`. The two batches run before
the pre-registration deposit are kept as pilots in `results-pilot-v0.1.0/`
and `results-predeposit-v0.2.0/`.

## Layout

```
paper1a-h2-ablation/
├── README.md
├── LICENSE                 MIT
├── CITATION.cff
├── CHANGELOG.md
├── run_h2.py               runner (docker and local modes, sham control)
├── summarise.py            builds RESULTS.md from results/
├── check_reproduction.py   compares a reproduction with the expected results
├── FROZEN_SHA256SUMS.txt   hashes of every file frozen at v0.2.0
├── DEPOSIT.md              GitHub and Zenodo steps
├── Run-All-H2.ps1          Windows convenience script
├── manifests/              fixed specification and predictions, one per test
├── docs/REPRODUCING.md     step-by-step reproduction, expected results
├── docs/EVIDENCE_RULES.md  presence and absence warrants, classification
├── experiments/H2/         receiver, source, compose file
└── results/                append-only evidence bundles
    └── H2-<I|X|A|P|N>/<docker|docker-sham>/run-NN/
```

## Modes

**docker** (the reported mode). Every run rebuilds the receiver and source
containers from scratch. The receiver runs as the unprivileged user `h2`;
`admin.py` runs as root inside the receiver container and is the
administrator identity for the Authority ablation.

**local** (development check). The same `receiver.py` runs on the host as an
unprivileged user, with the runner as root acting as the administrator.
Linux or macOS only. Local results are written under `results/H2-*/local/`
and are not the reported batch.

## Running

To reproduce the experiment, follow `docs/REPRODUCING.md`. In short:

```
python run_h2.py --dry-run
python run_h2.py --execute --mode docker --ablation all --runs 5 --yes --results reproduction
python run_h2.py --execute --mode docker --ablation all --runs 2 --sham --yes --results reproduction
python check_reproduction.py reproduction
```

## Evidence rules

`docs/EVIDENCE_RULES.md` holds the full rules. They implement the four
measurement requirements of Paper 1A Section 9: one condition removed; the
other two verified by evidence independent of the intervention; the removed
condition established absent affirmatively; and the operation's failure
never used as evidence of absence.

## Result interpretation

The runner reports PASS, FAIL or AMBIGUOUS per run, and a separate
restoration outcome. A PASS on H2-I, H2-X or H2-A supports H2 for this
mechanism: the dissociated state was produced and the unaffected conditions
were verified present. A PASS on H2-P supports the separation of structure
from outcome (Eq. 6). None of this establishes anything about other
mechanisms, about completeness (H1) or about reproducibility between
analysts (H3). The sham control shows that the classifier returns FAIL when
absence is predicted and nothing is applied; H2-N shows it returns no false
absence when something irrelevant is applied.

## Requirements

- Docker Desktop or Docker Engine with Compose v2 (docker mode)
- Python 3.10+, standard library only
- Root on Linux or macOS (local mode only)

## Author

Paul Guckian, Independent Researcher, London, United Kingdom
