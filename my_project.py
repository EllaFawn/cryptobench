"""CryptoBench: time key establishment, digital signatures and authenticated
encryption with pyca/cryptography, writing every timed run to raw.csv.

Usage:
    python my_project.py results/run-1
"""

import csv
import gc
import os
import platform
import subprocess
import sys
import time

import cryptography
from cryptography.hazmat.backends.openssl.backend import backend
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import (
    ec,
    ed25519,
    mldsa,
    mlkem,
    padding,
    rsa,
    x25519,
)
from cryptography.hazmat.primitives.ciphers.aead import (
    AESGCM,
    AESGCMSIV,
    ChaCha20Poly1305,
)

RUNS = 101  # run 0 is the warm-up
RSA_KEYGEN_RUNS = 21
MESSAGE_LENGTHS = [64, 1024, 16384, 1048576]

OAEP = padding.OAEP(
    mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None
)
PSS = padding.PSS(
    mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.DIGEST_LENGTH
)


# ---------------------------------------------------------------------------
# Timing
# ---------------------------------------------------------------------------


def bench(writer, part, algorithm, operation, fn, args=(), message_bytes=0,
          runs=RUNS, fresh_nonce=False):
    """Run fn(*args) `runs` times, timing each call on its own.

    With fresh_nonce, a new random 12 B nonce is generated before the clock
    starts and passed as the first argument.
    """
    print(f"  {algorithm:<20} {operation:<12} {message_bytes:>8} B "
          f"x{runs}", file=sys.stderr, flush=True)
    times = []
    gc.collect()
    gc.disable()  # keep the garbage collector from firing inside a timing
    try:
        for _ in range(runs):
            if fresh_nonce:
                nonce = os.urandom(12)
                start = time.perf_counter_ns()
                fn(nonce, *args)
                end = time.perf_counter_ns()
            else:
                start = time.perf_counter_ns()
                fn(*args)
                end = time.perf_counter_ns()
            times.append(end - start)
    finally:
        gc.enable()
    for run, ns in enumerate(times):
        writer.writerow([part, algorithm, operation, message_bytes, run, ns])


# ---------------------------------------------------------------------------
# Part 1: key establishment (KEMs)
# ---------------------------------------------------------------------------


def rsa_keygen(key_size):
    return rsa.generate_private_key(public_exponent=65537, key_size=key_size)


def rsa_encapsulate(public_key):
    secret = os.urandom(32)
    return secret, public_key.encrypt(secret, OAEP)


def rsa_decapsulate(private_key, ciphertext):
    return private_key.decrypt(ciphertext, OAEP)


def ecdh_encapsulate(curve, public_key):
    ephemeral = ec.generate_private_key(curve)
    secret = ephemeral.exchange(ec.ECDH(), public_key)
    ciphertext = ephemeral.public_key().public_bytes(
        serialization.Encoding.X962, serialization.PublicFormat.UncompressedPoint
    )
    return secret, ciphertext


def ecdh_decapsulate(curve, private_key, ciphertext):
    ephemeral = ec.EllipticCurvePublicKey.from_encoded_point(curve, ciphertext)
    return private_key.exchange(ec.ECDH(), ephemeral)


def x25519_encapsulate(public_key):
    ephemeral = x25519.X25519PrivateKey.generate()
    secret = ephemeral.exchange(public_key)
    return secret, ephemeral.public_key().public_bytes_raw()


def x25519_decapsulate(private_key, ciphertext):
    ephemeral = x25519.X25519PublicKey.from_public_bytes(ciphertext)
    return private_key.exchange(ephemeral)


def mlkem_encapsulate(public_key):
    return public_key.encapsulate()  # (shared secret, ciphertext)


def mlkem_decapsulate(private_key, ciphertext):
    return private_key.decapsulate(ciphertext)


def run_kem(writer, runs, rsa_runs):
    # Each entry: name, keygen function and args, encapsulate, decapsulate.
    kems = []
    for bits, name in [(3072, "RSA-OAEP-3072"), (7680, "RSA-OAEP-7680")]:
        kems.append((name, rsa_keygen, (bits,), rsa_encapsulate,
                     rsa_decapsulate, (), rsa_runs))
    for curve, name in [(ec.SECP256R1(), "ECDH-P-256"),
                        (ec.SECP384R1(), "ECDH-P-384"),
                        (ec.SECP521R1(), "ECDH-P-521")]:
        kems.append((name, ec.generate_private_key, (curve,),
                     ecdh_encapsulate, ecdh_decapsulate, (curve,), runs))
    kems.append(("X25519", x25519.X25519PrivateKey.generate, (),
                 x25519_encapsulate, x25519_decapsulate, (), runs))
    kems.append(("ML-KEM-768", mlkem.MLKEM768PrivateKey.generate, (),
                 mlkem_encapsulate, mlkem_decapsulate, (), runs))
    kems.append(("ML-KEM-1024", mlkem.MLKEM1024PrivateKey.generate, (),
                 mlkem_encapsulate, mlkem_decapsulate, (), runs))

    for name, keygen, keygen_args, encap, decap, extra, keygen_runs in kems:
        bench(writer, "kem", name, "keygen", keygen, keygen_args,
              runs=keygen_runs)

        # One key pair, made outside the timing, for the other operations.
        private_key = keygen(*keygen_args)
        public_key = private_key.public_key()

        bench(writer, "kem", name, "encapsulate", encap,
              (*extra, public_key), runs=runs)

        # Decapsulate the same ciphertext in every run.
        secret, ciphertext = encap(*extra, public_key)
        assert decap(*extra, private_key, ciphertext) == secret
        bench(writer, "kem", name, "decapsulate", decap,
              (*extra, private_key, ciphertext), runs=runs)


# ---------------------------------------------------------------------------
# Part 2: digital signatures
# ---------------------------------------------------------------------------


def run_signatures(writer, runs, rsa_runs):
    message = os.urandom(1024)  # one 1 KiB message for every algorithm

    # Each entry: name, keygen function and args, extra sign/verify args.
    schemes = []
    for bits, name in [(3072, "RSA-PSS-3072"), (7680, "RSA-PSS-7680")]:
        schemes.append((name, rsa_keygen, (bits,),
                        (PSS, hashes.SHA256()), rsa_runs))
    for curve, hash_alg, name in [(ec.SECP256R1(), hashes.SHA256(), "ECDSA-P-256"),
                                  (ec.SECP384R1(), hashes.SHA384(), "ECDSA-P-384"),
                                  (ec.SECP521R1(), hashes.SHA512(), "ECDSA-P-521")]:
        schemes.append((name, ec.generate_private_key, (curve,),
                        (ec.ECDSA(hash_alg),), runs))
    schemes.append(("Ed25519", ed25519.Ed25519PrivateKey.generate, (), (), runs))
    for cls, name in [(mldsa.MLDSA44PrivateKey, "ML-DSA-44"),
                      (mldsa.MLDSA65PrivateKey, "ML-DSA-65"),
                      (mldsa.MLDSA87PrivateKey, "ML-DSA-87")]:
        schemes.append((name, cls.generate, (), (), runs))

    for name, keygen, keygen_args, extra, keygen_runs in schemes:
        bench(writer, "signature", name, "keygen", keygen, keygen_args,
              runs=keygen_runs)

        private_key = keygen(*keygen_args)
        public_key = private_key.public_key()

        bench(writer, "signature", name, "sign", private_key.sign,
              (message, *extra), runs=runs)

        # Verify the same signature in every run (verify raises if invalid).
        signature = private_key.sign(message, *extra)
        public_key.verify(signature, message, *extra)
        bench(writer, "signature", name, "verify", public_key.verify,
              (signature, message, *extra), runs=runs)


# ---------------------------------------------------------------------------
# Part 3: authenticated encryption
# ---------------------------------------------------------------------------


def run_aead(writer, runs):
    ciphers = [
        ("AES-128-GCM", AESGCM, 16),
        ("AES-256-GCM", AESGCM, 32),
        ("ChaCha20-Poly1305", ChaCha20Poly1305, 32),
        ("AES-256-GCM-SIV", AESGCMSIV, 32),
    ]
    for name, cls, key_len in ciphers:
        for length in MESSAGE_LENGTHS:
            key = os.urandom(key_len)
            message = os.urandom(length)
            cipher = cls(key)

            # A fresh nonce per run, generated before the clock starts.
            bench(writer, "aead", name, "encrypt", cipher.encrypt,
                  (message, None), message_bytes=length, runs=runs,
                  fresh_nonce=True)

            # Decrypt the same ciphertext in every run.
            nonce = os.urandom(12)
            ciphertext = cipher.encrypt(nonce, message, None)
            assert cipher.decrypt(nonce, ciphertext, None) == message
            bench(writer, "aead", name, "decrypt", cipher.decrypt,
                  (nonce, ciphertext, None), message_bytes=length, runs=runs)


# ---------------------------------------------------------------------------
# Environment description (for Part 1 of the report)
# ---------------------------------------------------------------------------


def cpu_model():
    try:
        if sys.platform == "darwin":
            return subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"],
                                  capture_output=True, text=True).stdout.strip()
        if sys.platform.startswith("linux"):
            with open("/proc/cpuinfo") as f:
                for line in f:
                    if line.lower().startswith(("model name", "hardware", "model")):
                        return line.split(":", 1)[1].strip()
        if sys.platform == "win32":
            return platform.processor()
    except OSError:
        pass
    return platform.processor() or "unknown"


def memory_bytes():
    try:
        if sys.platform == "darwin":
            return int(subprocess.run(["sysctl", "-n", "hw.memsize"],
                                      capture_output=True, text=True).stdout)
        if hasattr(os, "sysconf"):
            return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
    except (OSError, ValueError):
        pass
    return None


def write_environment(out_dir):
    mem = memory_bytes()
    lines = [
        f"cpu_model: {cpu_model()}",
        f"architecture: {platform.machine()}",
        f"logical_cores: {os.cpu_count()}",
        f"memory_gib: {mem / 2**30:.1f}" if mem else "memory_gib: unknown",
        f"os: {platform.platform()}",
        f"python: {platform.python_version()}",
        f"cryptography: {cryptography.__version__}",
        f"openssl: {backend.openssl_version_text()}",
    ]
    with open(os.path.join(out_dir, "environment.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines), file=sys.stderr)


# ---------------------------------------------------------------------------


def main(out_dir, runs=RUNS, rsa_runs=RSA_KEYGEN_RUNS):
    os.makedirs(out_dir, exist_ok=True)
    write_environment(out_dir)
    started = time.perf_counter()
    with open(os.path.join(out_dir, "raw.csv"), "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["part", "algorithm", "operation", "message_bytes",
                         "run", "nanoseconds"])
        print("Key establishment", file=sys.stderr)
        run_kem(writer, runs, rsa_runs)
        print("Digital signatures", file=sys.stderr)
        run_signatures(writer, runs, rsa_runs)
        print("Authenticated encryption", file=sys.stderr)
        run_aead(writer, runs)
    print(f"Done in {time.perf_counter() - started:.0f} s; wrote "
          f"{os.path.join(out_dir, 'raw.csv')}", file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python my_project.py <output-directory>")
    main(sys.argv[1])
