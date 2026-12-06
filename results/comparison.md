# Comparison of run-1 and run-2

Median times in milliseconds, computed from each run's raw.csv. Ratio = run-2 / run-1: above 1 means run-2 was slower.

### Summary by algorithm family

Geometric mean of the ratio run-2 / run-1 over every operation (and message length) in the family, with the smallest and largest ratio.

| Family | Measurements | Geometric mean ratio | Smallest | Largest |
| --- | --: | --: | --: | --: |
| RSA-OAEP | 6 | 1.10 | 0.958 | 1.71 |
| ECDH | 9 | 0.262 | 0.0592 | 1.07 |
| X25519 | 3 | 0.955 | 0.938 | 0.969 |
| ML-KEM | 6 | 0.402 | 0.381 | 0.441 |
| RSA-PSS | 6 | 0.938 | 0.830 | 1.08 |
| ECDSA | 9 | 0.270 | 0.0577 | 1.02 |
| Ed25519 | 3 | 0.940 | 0.921 | 0.962 |
| ML-DSA | 9 | 1.09 | 0.917 | 1.43 |
| AES-GCM | 16 | 0.570 | 0.321 | 0.732 |
| ChaCha20-Poly1305 | 8 | 1.05 | 0.741 | 1.49 |
| AES-GCM-SIV | 8 | 0.628 | 0.548 | 0.693 |
| **All** | 83 | 0.610 | 0.0577 | 1.71 |

### Key establishment

| Algorithm | Operation | run-1 median (ms) | run-2 median (ms) | Ratio run-2 / run-1 |
| --- | --- | --: | --: | --: |
| RSA-OAEP-3072 | keygen | 82.2 | 141 | 1.71 |
| RSA-OAEP-3072 | encapsulate | 0.0364 | 0.0349 | 0.958 |
| RSA-OAEP-3072 | decapsulate | 1.45 | 1.57 | 1.08 |
| RSA-OAEP-7680 | keygen | 4730 | 4840 | 1.02 |
| RSA-OAEP-7680 | encapsulate | 0.182 | 0.180 | 0.989 |
| RSA-OAEP-7680 | decapsulate | 29.2 | 28.8 | 0.988 |
| ECDH-P-256 | keygen | 0.0129 | 0.0138 | 1.07 |
| ECDH-P-256 | encapsulate | 0.0630 | 0.0634 | 1.01 |
| ECDH-P-256 | decapsulate | 0.0501 | 0.0517 | 1.03 |
| ECDH-P-384 | keygen | 0.665 | 0.0815 | 0.123 |
| ECDH-P-384 | encapsulate | 1.33 | 0.269 | 0.202 |
| ECDH-P-384 | decapsulate | 0.674 | 0.183 | 0.272 |
| ECDH-P-521 | keygen | 1.54 | 0.0910 | 0.0592 |
| ECDH-P-521 | encapsulate | 3.07 | 0.301 | 0.0980 |
| ECDH-P-521 | decapsulate | 1.55 | 0.207 | 0.134 |
| X25519 | keygen | 0.0292 | 0.0274 | 0.938 |
| X25519 | encapsulate | 0.0603 | 0.0579 | 0.960 |
| X25519 | decapsulate | 0.0302 | 0.0293 | 0.969 |
| ML-KEM-768 | keygen | 0.141 | 0.0594 | 0.422 |
| ML-KEM-768 | encapsulate | 0.0378 | 0.0145 | 0.384 |
| ML-KEM-768 | decapsulate | 0.0554 | 0.0211 | 0.381 |
| ML-KEM-1024 | keygen | 0.193 | 0.0850 | 0.441 |
| ML-KEM-1024 | encapsulate | 0.0504 | 0.0201 | 0.399 |
| ML-KEM-1024 | decapsulate | 0.0735 | 0.0287 | 0.391 |

### Digital signatures

| Algorithm | Operation | run-1 median (ms) | run-2 median (ms) | Ratio run-2 / run-1 |
| --- | --- | --: | --: | --: |
| RSA-PSS-3072 | keygen | 93.2 | 80.8 | 0.867 |
| RSA-PSS-3072 | sign | 1.45 | 1.58 | 1.08 |
| RSA-PSS-3072 | verify | 0.0375 | 0.0350 | 0.934 |
| RSA-PSS-7680 | keygen | 4610 | 3830 | 0.830 |
| RSA-PSS-7680 | sign | 30.2 | 28.8 | 0.953 |
| RSA-PSS-7680 | verify | 0.185 | 0.181 | 0.982 |
| ECDSA-P-256 | keygen | 0.0133 | 0.0135 | 1.02 |
| ECDSA-P-256 | sign | 0.0310 | 0.0204 | 0.659 |
| ECDSA-P-256 | verify | 0.0723 | 0.0553 | 0.765 |
| ECDSA-P-384 | keygen | 0.673 | 0.0816 | 0.121 |
| ECDSA-P-384 | sign | 0.716 | 0.119 | 0.167 |
| ECDSA-P-384 | verify | 0.569 | 0.245 | 0.431 |
| ECDSA-P-521 | keygen | 1.57 | 0.0907 | 0.0577 |
| ECDSA-P-521 | sign | 1.65 | 0.189 | 0.115 |
| ECDSA-P-521 | verify | 1.27 | 0.335 | 0.263 |
| Ed25519 | keygen | 0.0294 | 0.0275 | 0.937 |
| Ed25519 | sign | 0.0312 | 0.0288 | 0.921 |
| Ed25519 | verify | 0.0845 | 0.0813 | 0.962 |
| ML-DSA-44 | keygen | 0.0526 | 0.0498 | 0.946 |
| ML-DSA-44 | sign | 0.113 | 0.161 | 1.43 |
| ML-DSA-44 | verify | 0.0417 | 0.0479 | 1.15 |
| ML-DSA-65 | keygen | 0.0988 | 0.0944 | 0.955 |
| ML-DSA-65 | sign | 0.199 | 0.279 | 1.41 |
| ML-DSA-65 | verify | 0.0678 | 0.0746 | 1.10 |
| ML-DSA-87 | keygen | 0.138 | 0.127 | 0.917 |
| ML-DSA-87 | sign | 0.351 | 0.336 | 0.958 |
| ML-DSA-87 | verify | 0.115 | 0.121 | 1.05 |

### Authenticated encryption

| Algorithm | Message (B) | Operation | run-1 median (ms) | run-2 median (ms) | Ratio run-2 / run-1 |
| --- | --- | --- | --: | --: | --: |
| AES-128-GCM | 64 | encrypt | 0.000700 | 0.000458 | 0.654 |
| AES-128-GCM | 64 | decrypt | 0.000600 | 0.000416 | 0.693 |
| AES-128-GCM | 1,024 | encrypt | 0.000900 | 0.000625 | 0.694 |
| AES-128-GCM | 1,024 | decrypt | 0.000800 | 0.000542 | 0.677 |
| AES-128-GCM | 16,384 | encrypt | 0.00390 | 0.00267 | 0.684 |
| AES-128-GCM | 16,384 | decrypt | 0.00380 | 0.00250 | 0.658 |
| AES-128-GCM | 1,048,576 | encrypt | 0.403 | 0.129 | 0.321 |
| AES-128-GCM | 1,048,576 | decrypt | 0.375 | 0.126 | 0.336 |
| AES-256-GCM | 64 | encrypt | 0.000800 | 0.000458 | 0.573 |
| AES-256-GCM | 64 | decrypt | 0.000600 | 0.000396 | 0.659 |
| AES-256-GCM | 1,024 | encrypt | 0.00100 | 0.000625 | 0.625 |
| AES-256-GCM | 1,024 | decrypt | 0.000800 | 0.000583 | 0.729 |
| AES-256-GCM | 16,384 | encrypt | 0.00410 | 0.00300 | 0.732 |
| AES-256-GCM | 16,384 | decrypt | 0.00400 | 0.00287 | 0.719 |
| AES-256-GCM | 1,048,576 | encrypt | 0.420 | 0.153 | 0.364 |
| AES-256-GCM | 1,048,576 | decrypt | 0.407 | 0.150 | 0.369 |
| ChaCha20-Poly1305 | 64 | encrypt | 0.000900 | 0.000667 | 0.741 |
| ChaCha20-Poly1305 | 64 | decrypt | 0.000700 | 0.000584 | 0.834 |
| ChaCha20-Poly1305 | 1,024 | encrypt | 0.00120 | 0.00117 | 0.973 |
| ChaCha20-Poly1305 | 1,024 | decrypt | 0.00110 | 0.00112 | 1.02 |
| ChaCha20-Poly1305 | 16,384 | encrypt | 0.00660 | 0.00975 | 1.48 |
| ChaCha20-Poly1305 | 16,384 | decrypt | 0.00650 | 0.00967 | 1.49 |
| ChaCha20-Poly1305 | 1,048,576 | encrypt | 0.561 | 0.578 | 1.03 |
| ChaCha20-Poly1305 | 1,048,576 | decrypt | 0.542 | 0.580 | 1.07 |
| AES-256-GCM-SIV | 64 | encrypt | 0.00190 | 0.00104 | 0.548 |
| AES-256-GCM-SIV | 64 | decrypt | 0.00170 | 0.00100 | 0.588 |
| AES-256-GCM-SIV | 1,024 | encrypt | 0.00370 | 0.00237 | 0.642 |
| AES-256-GCM-SIV | 1,024 | decrypt | 0.00360 | 0.00229 | 0.637 |
| AES-256-GCM-SIV | 16,384 | encrypt | 0.0338 | 0.0234 | 0.693 |
| AES-256-GCM-SIV | 16,384 | decrypt | 0.0337 | 0.0233 | 0.692 |
| AES-256-GCM-SIV | 1,048,576 | encrypt | 2.31 | 1.43 | 0.620 |
| AES-256-GCM-SIV | 1,048,576 | decrypt | 2.32 | 1.44 | 0.619 |
