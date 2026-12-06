# Comparison of run-1 and run-2

Median times in milliseconds, computed from each run's raw.csv. Ratio = run-2 / run-1: above 1 means run-2 was slower.

### Summary by algorithm family

Geometric mean of the ratio run-2 / run-1 over every operation (and message length) in the family, with the smallest and largest ratio.

| Family | Measurements | Geometric mean ratio | Smallest | Largest |
| --- | --: | --: | --: | --: |
| RSA-OAEP | 6 | 1.16 | 0.988 | 1.58 |
| ECDH | 9 | 0.265 | 0.0603 | 1.08 |
| X25519 | 3 | 0.964 | 0.939 | 0.991 |
| ML-KEM | 6 | 0.406 | 0.383 | 0.445 |
| RSA-PSS | 6 | 1.07 | 0.937 | 1.57 |
| ECDSA | 9 | 0.271 | 0.0576 | 0.999 |
| Ed25519 | 3 | 0.949 | 0.923 | 0.989 |
| ML-DSA | 9 | 1.04 | 0.919 | 1.17 |
| AES-GCM | 16 | 0.589 | 0.321 | 0.752 |
| ChaCha20-Poly1305 | 8 | 1.07 | 0.741 | 1.49 |
| AES-GCM-SIV | 8 | 0.635 | 0.570 | 0.693 |
| **All** | 83 | 0.622 | 0.0576 | 1.58 |

### Key establishment

| Algorithm | Operation | run-1 median (ms) | run-2 median (ms) | Ratio run-2 / run-1 |
| --- | --- | --: | --: | --: |
| RSA-OAEP-3072 | keygen | 82.2 | 130 | 1.58 |
| RSA-OAEP-3072 | encapsulate | 0.0364 | 0.0365 | 1.00 |
| RSA-OAEP-3072 | decapsulate | 1.45 | 1.57 | 1.08 |
| RSA-OAEP-7680 | keygen | 4730 | 6970 | 1.47 |
| RSA-OAEP-7680 | encapsulate | 0.182 | 0.181 | 0.991 |
| RSA-OAEP-7680 | decapsulate | 29.2 | 28.8 | 0.988 |
| ECDH-P-256 | keygen | 0.0129 | 0.0139 | 1.08 |
| ECDH-P-256 | encapsulate | 0.0630 | 0.0635 | 1.01 |
| ECDH-P-256 | decapsulate | 0.0501 | 0.0513 | 1.02 |
| ECDH-P-384 | keygen | 0.665 | 0.0820 | 0.123 |
| ECDH-P-384 | encapsulate | 1.33 | 0.277 | 0.208 |
| ECDH-P-384 | decapsulate | 0.674 | 0.187 | 0.277 |
| ECDH-P-521 | keygen | 1.54 | 0.0927 | 0.0603 |
| ECDH-P-521 | encapsulate | 3.07 | 0.309 | 0.101 |
| ECDH-P-521 | decapsulate | 1.55 | 0.210 | 0.136 |
| X25519 | keygen | 0.0292 | 0.0274 | 0.939 |
| X25519 | encapsulate | 0.0603 | 0.0580 | 0.962 |
| X25519 | decapsulate | 0.0302 | 0.0299 | 0.991 |
| ML-KEM-768 | keygen | 0.141 | 0.0597 | 0.424 |
| ML-KEM-768 | encapsulate | 0.0378 | 0.0145 | 0.384 |
| ML-KEM-768 | decapsulate | 0.0554 | 0.0212 | 0.383 |
| ML-KEM-1024 | keygen | 0.193 | 0.0857 | 0.445 |
| ML-KEM-1024 | encapsulate | 0.0504 | 0.0205 | 0.406 |
| ML-KEM-1024 | decapsulate | 0.0735 | 0.0294 | 0.401 |

### Digital signatures

| Algorithm | Operation | run-1 median (ms) | run-2 median (ms) | Ratio run-2 / run-1 |
| --- | --- | --: | --: | --: |
| RSA-PSS-3072 | keygen | 93.2 | 146 | 1.57 |
| RSA-PSS-3072 | sign | 1.45 | 1.60 | 1.10 |
| RSA-PSS-3072 | verify | 0.0375 | 0.0351 | 0.937 |
| RSA-PSS-7680 | keygen | 4610 | 4470 | 0.969 |
| RSA-PSS-7680 | sign | 30.2 | 28.8 | 0.954 |
| RSA-PSS-7680 | verify | 0.185 | 0.181 | 0.979 |
| ECDSA-P-256 | keygen | 0.0133 | 0.0133 | 0.999 |
| ECDSA-P-256 | sign | 0.0310 | 0.0207 | 0.667 |
| ECDSA-P-256 | verify | 0.0723 | 0.0553 | 0.764 |
| ECDSA-P-384 | keygen | 0.673 | 0.0834 | 0.124 |
| ECDSA-P-384 | sign | 0.716 | 0.119 | 0.167 |
| ECDSA-P-384 | verify | 0.569 | 0.245 | 0.431 |
| ECDSA-P-521 | keygen | 1.57 | 0.0905 | 0.0576 |
| ECDSA-P-521 | sign | 1.65 | 0.189 | 0.115 |
| ECDSA-P-521 | verify | 1.27 | 0.334 | 0.263 |
| Ed25519 | keygen | 0.0294 | 0.0275 | 0.937 |
| Ed25519 | sign | 0.0312 | 0.0288 | 0.923 |
| Ed25519 | verify | 0.0845 | 0.0836 | 0.989 |
| ML-DSA-44 | keygen | 0.0526 | 0.0498 | 0.947 |
| ML-DSA-44 | sign | 0.113 | 0.128 | 1.13 |
| ML-DSA-44 | verify | 0.0417 | 0.0479 | 1.15 |
| ML-DSA-65 | keygen | 0.0988 | 0.0941 | 0.952 |
| ML-DSA-65 | sign | 0.199 | 0.233 | 1.17 |
| ML-DSA-65 | verify | 0.0678 | 0.0747 | 1.10 |
| ML-DSA-87 | keygen | 0.138 | 0.127 | 0.919 |
| ML-DSA-87 | sign | 0.351 | 0.336 | 0.958 |
| ML-DSA-87 | verify | 0.115 | 0.121 | 1.05 |

### Authenticated encryption

| Algorithm | Message (B) | Operation | run-1 median (ms) | run-2 median (ms) | Ratio run-2 / run-1 |
| --- | --- | --- | --: | --: | --: |
| AES-128-GCM | 64 | encrypt | 0.000700 | 0.000500 | 0.714 |
| AES-128-GCM | 64 | decrypt | 0.000600 | 0.000417 | 0.695 |
| AES-128-GCM | 1,024 | encrypt | 0.000900 | 0.000625 | 0.694 |
| AES-128-GCM | 1,024 | decrypt | 0.000800 | 0.000583 | 0.729 |
| AES-128-GCM | 16,384 | encrypt | 0.00390 | 0.00267 | 0.684 |
| AES-128-GCM | 16,384 | decrypt | 0.00380 | 0.00250 | 0.658 |
| AES-128-GCM | 1,048,576 | encrypt | 0.403 | 0.129 | 0.321 |
| AES-128-GCM | 1,048,576 | decrypt | 0.375 | 0.128 | 0.343 |
| AES-256-GCM | 64 | encrypt | 0.000800 | 0.000500 | 0.625 |
| AES-256-GCM | 64 | decrypt | 0.000600 | 0.000417 | 0.695 |
| AES-256-GCM | 1,024 | encrypt | 0.00100 | 0.000708 | 0.708 |
| AES-256-GCM | 1,024 | decrypt | 0.000800 | 0.000583 | 0.729 |
| AES-256-GCM | 16,384 | encrypt | 0.00410 | 0.00308 | 0.752 |
| AES-256-GCM | 16,384 | decrypt | 0.00400 | 0.00287 | 0.719 |
| AES-256-GCM | 1,048,576 | encrypt | 0.420 | 0.157 | 0.373 |
| AES-256-GCM | 1,048,576 | decrypt | 0.407 | 0.150 | 0.368 |
| ChaCha20-Poly1305 | 64 | encrypt | 0.000900 | 0.000667 | 0.741 |
| ChaCha20-Poly1305 | 64 | decrypt | 0.000700 | 0.000625 | 0.893 |
| ChaCha20-Poly1305 | 1,024 | encrypt | 0.00120 | 0.00121 | 1.01 |
| ChaCha20-Poly1305 | 1,024 | decrypt | 0.00110 | 0.00112 | 1.02 |
| ChaCha20-Poly1305 | 16,384 | encrypt | 0.00660 | 0.00975 | 1.48 |
| ChaCha20-Poly1305 | 16,384 | decrypt | 0.00650 | 0.00971 | 1.49 |
| ChaCha20-Poly1305 | 1,048,576 | encrypt | 0.561 | 0.578 | 1.03 |
| ChaCha20-Poly1305 | 1,048,576 | decrypt | 0.542 | 0.581 | 1.07 |
| AES-256-GCM-SIV | 64 | encrypt | 0.00190 | 0.00108 | 0.570 |
| AES-256-GCM-SIV | 64 | decrypt | 0.00170 | 0.00100 | 0.588 |
| AES-256-GCM-SIV | 1,024 | encrypt | 0.00370 | 0.00237 | 0.642 |
| AES-256-GCM-SIV | 1,024 | decrypt | 0.00360 | 0.00233 | 0.648 |
| AES-256-GCM-SIV | 16,384 | encrypt | 0.0338 | 0.0234 | 0.693 |
| AES-256-GCM-SIV | 16,384 | decrypt | 0.0337 | 0.0233 | 0.692 |
| AES-256-GCM-SIV | 1,048,576 | encrypt | 2.31 | 1.46 | 0.630 |
| AES-256-GCM-SIV | 1,048,576 | decrypt | 2.32 | 1.46 | 0.631 |
