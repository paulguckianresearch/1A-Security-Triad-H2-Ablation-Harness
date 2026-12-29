# Reproducing the Experiment

These steps repeat the controlled ablation reported in Section 6.6 of the
paper. No file listed in `FROZEN_SHA256SUMS.txt` has changed since the
v0.2.0 pre-registration release.

## 1. What you need

- Docker Desktop, or Docker Engine with Compose v2. The reported batch used
  Docker 20.10.16 and Compose 2.6.0 on Windows 10.
- Python 3.10 or later. Only the standard library is used.
- Internet access on the first run, to pull the `python:3.10-slim` image.
- TCP port 18082 free on the local host.

On Windows, unpack the archive outside a cloud-synchronised folder such as
OneDrive. Files that exist only online cannot be read by the runner.

## 2. Check the harness

```
python run_h2.py --dry-run
```

Compare the printed SHA-256 values with `FROZEN_SHA256SUMS.txt`. They must
match. If they do not, the usual cause is that Git converted line endings;
download the Zenodo archive instead of cloning.

## 3. Run

Write to a new folder so that the deposited evidence is left as it is.

```
python run_h2.py --execute --mode docker --ablation all --runs 5 --yes --results reproduction
python run_h2.py --execute --mode docker --ablation all --runs 2 --sham --yes --results reproduction
python check_reproduction.py reproduction
```

Each run rebuilds both containers. The reported batch took about 25
seconds a run, 12 minutes in all.

`summarise.py` and `Run-All-H2.ps1` read and write the deposited `results/`
folder, so do not use them for a reproduction.

## 4. Configurations and expected results

Values are (Interface, Execution Pathway, Authority, Operation). Every
baseline and every restoration is expected to be (1, 1, 1, 1).

| Test | Configuration changed | Full specification | Expected | Outcome |
|------|-----------------------|-----------------------------|----------|---------|
| H2-I | admission policy denies the source address | `manifests/H2-I.yaml` | (0, 1, 1, 0) | PASS |
| H2-X | route from admission to worker switched off | `manifests/H2-X.yaml` | (1, 0, 1, 0) | PASS |
| H2-A | group write permission on the state withdrawn | `manifests/H2-A.yaml` | (1, 1, 0, 0) | PASS |
| H2-P | worker content rule refuses the value 42 | `manifests/H2-P.yaml` | (1, 1, 1, 0) | PASS |
| H2-N | log verbosity changed | `manifests/H2-N.yaml` | (1, 1, 1, 1) | PASS |
| Sham of I, X, A | nothing | as for the denial | observed (1, 1, 1, 1) | FAIL |

A sham tests a denial's prediction with no intervention applied, so FAIL is
the correct result. A full reproduction gives 25 PASS, 25 restorations and
6 sham FAIL.

Any other result is informative and should be kept. FAIL on a test means
that evidence contradicted a prediction. AMBIGUOUS means that required
evidence was missing.

## 5. Evidence for each run

Each `H2-*/<mode>/run-NN/` folder holds:

| File | Contents |
|------|----------|
| `record.json` | predicted and observed values, outcome, evidence summary, source hashes |
| `manifest.snapshot.yaml` | the specification and prediction used |
| `baseline.*`, `post.*`, `restored.*` | event log, state and access-control state in each phase |
| `docker-compose.resolved.yaml`, `docker.images.txt`, `versions.txt` | the environment |
| `checksums.sha256` | hashes of the files in the folder |

`docs/EVIDENCE_RULES.md` states what evidence each value requires.

## 6. Run numbering in the deposited batch

The reported H2-I runs are numbered 02 to 06; the other tests are numbered
01 to 05. The runner takes the next number after the highest existing run
folder, so a folder with no record in it uses up a number. The release
holds no record for H2-I run 01.

## 7. What a reproduction would show

It would show that the procedure gives the same result in other hands on
this one constructed receiver. It would not extend the result to other
mechanisms. At the time of writing no independent reproduction has been
reported. Reports are welcome as issues on the GitHub repository.
