"""Compare two runs of my_project.py: medians side by side, with the ratio.

Usage:
    python compare_runs.py results/run-1 results/run-2

Writes results/comparison.md (next to the two run folders). The ratio is
run B / run A, so a ratio above 1 means run B was slower.
"""

import math
import os
import sys

import analyse as a

# Algorithm families, for a summary of how each kind of algorithm changed.
FAMILIES = {
    "RSA-OAEP": ["RSA-OAEP-3072", "RSA-OAEP-7680"],
    "ECDH": ["ECDH-P-256", "ECDH-P-384", "ECDH-P-521"],
    "X25519": ["X25519"],
    "ML-KEM": ["ML-KEM-768", "ML-KEM-1024"],
    "RSA-PSS": ["RSA-PSS-3072", "RSA-PSS-7680"],
    "ECDSA": ["ECDSA-P-256", "ECDSA-P-384", "ECDSA-P-521"],
    "Ed25519": ["Ed25519"],
    "ML-DSA": ["ML-DSA-44", "ML-DSA-65", "ML-DSA-87"],
    "AES-GCM": ["AES-128-GCM", "AES-256-GCM"],
    "ChaCha20-Poly1305": ["ChaCha20-Poly1305"],
    "AES-GCM-SIV": ["AES-256-GCM-SIV"],
}

PARTS = [
    ("Key establishment", "kem", a.KEM_ALGS, a.KEM_OPS, [0]),
    ("Digital signatures", "signature", a.SIG_ALGS, a.SIG_OPS, [0]),
    ("Authenticated encryption", "aead", a.AEAD_ALGS, a.AEAD_OPS, a.LENGTHS),
]


def geometric_mean(values):
    return math.exp(sum(math.log(v) for v in values) / len(values))


def comparison_table(title, part, algs, ops, lengths, sa, sb, name_a, name_b):
    with_length = part == "aead"
    head = ["Algorithm"] + (["Message (B)"] if with_length else []) + ["Operation",
            f"{name_a} median (ms)", f"{name_b} median (ms)", f"Ratio {name_b} / {name_a}"]
    align = ["---"] * (3 if with_length else 2) + ["--:"] * 3
    lines = [f"### {title}", "", "| " + " | ".join(head) + " |",
             "| " + " | ".join(align) + " |"]
    for alg in algs:
        for n in lengths:
            for op in ops:
                key = (part, alg, op, n)
                ma, mb = sa[key]["median"], sb[key]["median"]
                cells = [alg] + ([a.size_label(n)] if with_length else []) + [
                    op, a.sig3(ma), a.sig3(mb), a.sig3(mb / ma)]
                lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def family_summary(sa, sb, name_a, name_b):
    lines = ["### Summary by algorithm family", "",
             f"Geometric mean of the ratio {name_b} / {name_a} over every operation "
             "(and message length) in the family, with the smallest and largest ratio.", "",
             "| Family | Measurements | Geometric mean ratio | Smallest | Largest |",
             "| --- | --: | --: | --: | --: |"]
    for family, algs in FAMILIES.items():
        ratios = [sb[k]["median"] / sa[k]["median"] for k in sa if k[1] in algs]
        lines.append(f"| {family} | {len(ratios)} | {a.sig3(geometric_mean(ratios))} | "
                     f"{a.sig3(min(ratios))} | {a.sig3(max(ratios))} |")
    every = [sb[k]["median"] / sa[k]["median"] for k in sa]
    lines.append(f"| **All** | {len(every)} | {a.sig3(geometric_mean(every))} | "
                 f"{a.sig3(min(every))} | {a.sig3(max(every))} |")
    return "\n".join(lines) + "\n"


def main(dir_a, dir_b):
    sa = a.stats(a.load(os.path.join(dir_a, "raw.csv")))
    sb = a.stats(a.load(os.path.join(dir_b, "raw.csv")))
    missing = set(sa) ^ set(sb)
    if missing:
        sys.exit(f"The two runs do not have the same measurements: {sorted(missing)[:5]}")

    name_a = os.path.basename(os.path.normpath(dir_a))
    name_b = os.path.basename(os.path.normpath(dir_b))
    out = [f"# Comparison of {name_a} and {name_b}", "",
           f"Median times in milliseconds, computed from each run's raw.csv. "
           f"Ratio = {name_b} / {name_a}: above 1 means {name_b} was slower.", "",
           family_summary(sa, sb, name_a, name_b)]
    for title, part, algs, ops, lengths in PARTS:
        out.append(comparison_table(title, part, algs, ops, lengths, sa, sb, name_a, name_b))

    path = os.path.join(os.path.dirname(os.path.normpath(dir_a)), "comparison.md")
    with open(path, "w") as f:
        f.write("\n".join(out))
    print(f"Wrote {path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python compare_runs.py <run-A directory> <run-B directory>")
    main(sys.argv[1], sys.argv[2])
