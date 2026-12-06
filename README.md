# CryptoBench

Running times of classical and post-quantum algorithms in pyca/cryptography:
key establishment, digital signatures and authenticated encryption.

| File | What it is |
|---|---|
| `my_project.py` | The benchmark. Writes `raw.csv` (and `environment.txt`) to the directory given on the command line. |
| `analyse.py` | Computes median and IQR from `raw.csv` and writes the tables and plots. |
| `compare_runs.py` | Puts the medians of the two runs side by side with their ratio, and writes `results/comparison.md`. |
| `results/run-1/` | Environment 1: desktop PC (AMD Ryzen, Windows 11), mains power |
| `results/run-2/` | Environment 2: MacBook Air M1 (8 GB), on battery |

## Reproduce

Both environments use Python 3.13.17 and the package versions in `requirements.txt`.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python my_project.py results/run-1
python analyse.py results/run-1 "Environment 1: Desktop PC, mains power"
python analyse.py results/run-2 "Environment 2: MacBook Air M1, on battery"
python compare_runs.py results/run-1 results/run-2
```

`my_project.py` takes about 5 minutes on an Apple M1. Close other programs
while it runs, and leave the machine alone until it prints `Done`.
