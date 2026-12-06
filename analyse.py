"""Turn a raw.csv from my_project.py into the report's tables and plots.

Usage:
    python analyse.py results/run-1 "Environment 1: MacBook Air M1, mains power"

Writes into the same directory:
    summary.csv   median and IQR (ms) of every measurement
    tables.md     the three report tables in Markdown
    tables.tex    the same tables in LaTeX (booktabs)
    kem.png/.pdf, signature.png/.pdf, aead.png/.pdf   the three plots
"""

import csv
import math
import os
import statistics
import sys
from collections import defaultdict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402

# Order of rows and bars, as in Tables 1 to 3 of the brief.
KEM_ALGS = ["RSA-OAEP-3072", "RSA-OAEP-7680", "ECDH-P-256", "ECDH-P-384",
            "ECDH-P-521", "X25519", "ML-KEM-768", "ML-KEM-1024"]
SIG_ALGS = ["RSA-PSS-3072", "RSA-PSS-7680", "ECDSA-P-256", "ECDSA-P-384",
            "ECDSA-P-521", "Ed25519", "ML-DSA-44", "ML-DSA-65", "ML-DSA-87"]
AEAD_ALGS = ["AES-128-GCM", "AES-256-GCM", "ChaCha20-Poly1305",
             "AES-256-GCM-SIV"]
KEM_OPS = ["keygen", "encapsulate", "decapsulate"]
SIG_OPS = ["keygen", "sign", "verify"]
AEAD_OPS = ["encrypt", "decrypt"]
LENGTHS = [64, 1024, 16384, 1048576]

# Categorical palette (validated for colour-vision deficiency on white).
COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600"]
MARKERS = ["o", "s", "^", "D"]
INK = "#333333"
plt.rcParams["font.size"] = 11
GRID = "#dddddd"


def load(path):
    """Group run times (ns) by (part, algorithm, operation, message_bytes)."""
    runs = defaultdict(dict)
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            key = (row["part"], row["algorithm"], row["operation"],
                   int(row["message_bytes"]))
            runs[key][int(row["run"])] = int(row["nanoseconds"])
    return runs


def stats(runs):
    """Median and IQR in ms of every measurement, leaving out run 0."""
    out = {}
    for key, by_run in runs.items():
        times = [ns / 1e6 for run, ns in sorted(by_run.items()) if run != 0]
        q1, _, q3 = statistics.quantiles(times, n=4)
        out[key] = {"median": statistics.median(times), "iqr": q3 - q1,
                    "n": len(times)}
    return out


def sig3(x):
    """Format x to three significant figures, without exponent notation."""
    if x == 0:
        return "0"
    x = float(f"{x:.3g}")  # round first, so 0.00009999 becomes 0.000100
    decimals = 2 - math.floor(math.log10(abs(x)))
    if decimals <= 0:
        return str(int(round(x, decimals)))
    return f"{x:.{decimals}f}"


def size_label(n):
    return f"{n:,}"


# ---------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------


def table_rows(s, part, algs, ops, lengths=(0,)):
    rows = []
    for alg in algs:
        for length in lengths:
            cells = []
            for op in ops:
                m = s[(part, alg, op, length)]
                cells += [sig3(m["median"]), sig3(m["iqr"])]
            rows.append((alg, length, cells))
    return rows


def markdown_table(title, rows, ops, with_length=False):
    head = ["Algorithm"] + (["Message (B)"] if with_length else [])
    head += [f"{op} {stat}" for op in ops for stat in ("median", "IQR")]
    align = ["---"] * (2 if with_length else 1) + ["--:"] * (2 * len(ops))
    lines = [f"### {title}", "", "| " + " | ".join(head) + " |",
             "| " + " | ".join(align) + " |"]
    for alg, length, cells in rows:
        first = [alg] + ([size_label(length)] if with_length else [])
        lines.append("| " + " | ".join(first + cells) + " |")
    return "\n".join(lines) + "\n"


def latex_table(caption, rows, ops, with_length=False):
    lead = 2 if with_length else 1
    cols = "l" * lead + "rr" * len(ops)
    tops = " & ".join(rf"\multicolumn{{2}}{{c}}{{\texttt{{{op}}}}}" for op in ops)
    rules = " ".join(rf"\cmidrule(lr){{{lead + 1 + 2 * i}-{lead + 2 + 2 * i}}}"
                     for i in range(len(ops)))
    sub = " & ".join(["Median & IQR"] * len(ops))
    first_head = "Algorithm" + (" & Message (B)" if with_length else "")
    lines = [r"\begin{table}[ht]", r"\centering", rf"\begin{{tabular}}{{{cols}}}",
             r"\toprule", "&" * lead + " " + tops + r" \\", rules,
             f"{first_head} & {sub} " + r"\\", r"\midrule"]
    for alg, length, cells in rows:
        first = [rf"\texttt{{{alg}}}"] + ([f"{length:,}".replace(",", "{,}")]
                                          if with_length else [])
        lines.append(" & ".join(first + cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}", rf"\caption{{{caption}}}",
              r"\end{table}", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Plots
# ---------------------------------------------------------------------------


def plain_number(value, _pos):
    """Tick label like 0.01, 0.1, 1, 10 rather than 10^-2, 10^-1, ..."""
    return f"{value:g}" if value >= 1e-4 else f"{value:.0e}"


def style_axes(ax):
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(plain_number))
    ax.set_axisbelow(True)
    ax.grid(axis="y", which="major", color=GRID, linewidth=0.8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK)
    ax.tick_params(colors=INK, labelsize=10)


def bar_plot(s, part, algs, ops, title, path):
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    width = 0.8 / len(ops)
    for i, op in enumerate(ops):
        xs = [j + (i - (len(ops) - 1) / 2) * width for j in range(len(algs))]
        ys = [s[(part, alg, op, 0)]["median"] for alg in algs]
        ax.bar(xs, ys, width, label=op, color=COLOURS[i],
               edgecolor="white", linewidth=1.5)  # 2px gap between bars
    ax.set_yscale("log")
    ax.set_xticks(range(len(algs)))
    ax.set_xticklabels(algs, rotation=30, ha="right", fontfamily="monospace")
    ax.set_ylabel("Median time (ms, log scale)", color=INK)
    ax.set_xlabel("Algorithm", color=INK)
    ax.set_title(title, color=INK, fontsize=12)
    style_axes(ax)
    ax.legend(frameon=False, ncols=len(ops), loc="upper right",
              prop={"family": "monospace", "size": 10})
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(f"{path}.{ext}", dpi=200)
    plt.close(fig)


def line_plot(s, title, path):
    fig, ax = plt.subplots(figsize=(7, 4.6))
    for i, alg in enumerate(AEAD_ALGS):
        ys = [s[("aead", alg, "encrypt", n)]["median"] for n in LENGTHS]
        ax.plot(LENGTHS, ys, label=alg, color=COLOURS[i], linewidth=2,
                marker=MARKERS[i], markersize=7)
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xticks(LENGTHS)
    ax.set_xticklabels([size_label(n) for n in LENGTHS])
    ax.set_xlabel("Message length (B, log scale)", color=INK)
    ax.set_ylabel("Median encrypt time (ms, log scale)", color=INK)
    ax.set_title(title, color=INK, fontsize=12)
    style_axes(ax)
    ax.grid(axis="x", which="major", color=GRID, linewidth=0.8)
    ax.legend(frameon=False, prop={"family": "monospace", "size": 10})
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(f"{path}.{ext}", dpi=200)
    plt.close(fig)


# ---------------------------------------------------------------------------


def main(run_dir, label):
    s = stats(load(os.path.join(run_dir, "raw.csv")))
    suffix = f" ({label})" if label else ""

    with open(os.path.join(run_dir, "summary.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["part", "algorithm", "operation", "message_bytes", "runs",
                    "median_ms", "iqr_ms"])
        for (part, alg, op, n), m in sorted(s.items()):
            w.writerow([part, alg, op, n, m["n"], f"{m['median']:.6g}",
                        f"{m['iqr']:.6g}"])

    kem = table_rows(s, "kem", KEM_ALGS, KEM_OPS)
    sig = table_rows(s, "signature", SIG_ALGS, SIG_OPS)
    aead = table_rows(s, "aead", AEAD_ALGS, AEAD_OPS, LENGTHS)
    with open(os.path.join(run_dir, "tables.md"), "w") as f:
        f.write(f"Times in milliseconds{suffix}.\n\n")
        f.write(markdown_table("Key establishment", kem, KEM_OPS) + "\n")
        f.write(markdown_table("Digital signatures", sig, SIG_OPS) + "\n")
        f.write(markdown_table("Authenticated encryption", aead, AEAD_OPS,
                               with_length=True))
    with open(os.path.join(run_dir, "tables.tex"), "w") as f:
        f.write(latex_table(f"Key establishment, times in ms{suffix}.", kem, KEM_OPS))
        f.write(latex_table(f"Digital signatures, times in ms{suffix}.", sig, SIG_OPS))
        f.write(latex_table(f"Authenticated encryption, times in ms{suffix}.",
                            aead, AEAD_OPS, with_length=True))

    bar_plot(s, "kem", KEM_ALGS, KEM_OPS, f"Key establishment{suffix}",
             os.path.join(run_dir, "kem"))
    bar_plot(s, "signature", SIG_ALGS, SIG_OPS, f"Digital signatures{suffix}",
             os.path.join(run_dir, "signature"))
    line_plot(s, f"Authenticated encryption: encrypt\n{label}" if label
              else "Authenticated encryption: encrypt",
              os.path.join(run_dir, "aead"))
    print(f"Wrote tables and plots to {run_dir}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit('usage: python analyse.py <run-directory> ["label"]')
    main(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else "")
