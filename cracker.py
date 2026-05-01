# cracker.py — Hash cracking logic
# Provides hash_word() and crack() used by the Flask app
# Supports all hashlib algorithms plus the custom CARDS algorithm

import hashlib
from typing import Iterable

from cards import generate_final_key

# ---------------------------------------------------------------------------
# Task 3.1 — Constants and metadata
# ---------------------------------------------------------------------------

# All supported algorithm keys
SUPPORTED_ALGOS = {
    "md5", "sha1", "sha224", "sha256", "sha384", "sha512",
    "sha3_256", "sha3_512", "blake2b", "blake2s", "CARDS"
}

# Fixed empty joker used when cracking CARDS hashes — deterministic, no salt
CARDS_JOKER = ""

# Display metadata for each algorithm: name shown in UI and expected hex digest length
ALGO_INFO = {
    "md5":      {"display": "MD5",            "hex_length": 32},
    "sha1":     {"display": "SHA-1",          "hex_length": 40},
    "sha224":   {"display": "SHA-224",        "hex_length": 56},
    "sha256":   {"display": "SHA-256",        "hex_length": 64},
    "sha384":   {"display": "SHA-384",        "hex_length": 96},
    "sha512":   {"display": "SHA-512",        "hex_length": 128},
    "sha3_256": {"display": "SHA3-256",       "hex_length": 64},
    "sha3_512": {"display": "SHA3-512",       "hex_length": 128},
    "blake2b":  {"display": "BLAKE2b",        "hex_length": 128},
    "blake2s":  {"display": "BLAKE2s",        "hex_length": 64},
    "CARDS":    {"display": "CARDS (Custom)", "hex_length": 64, "is_custom": True},
}


# ---------------------------------------------------------------------------
# Task 3.2 — hash_word
# ---------------------------------------------------------------------------

def hash_word(word: str, algo: str) -> str:
    """Hash a single word with the given algorithm.

    For standard algorithms delegates to hashlib.
    For CARDS calls generate_final_key(word, joker_value=CARDS_JOKER).
    Raises ValueError for unknown algo.
    """
    if algo not in SUPPORTED_ALGOS:
        raise ValueError(f"Unknown algorithm: {algo!r}. Supported: {SUPPORTED_ALGOS}")

    if algo == "CARDS":
        return generate_final_key(word, joker_value=CARDS_JOKER)

    return hashlib.new(algo, word.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Task 3.3 — crack
# ---------------------------------------------------------------------------

def crack(target_hash: str, algo: str, word_iter: Iterable[str]) -> dict:
    """Attempt to crack target_hash by iterating over word_iter.

    Returns {"found": True, "password": word, "words_checked": n}
         or {"found": False, "words_checked": n}.
    Raises ValueError for unknown algo.
    """
    if algo not in SUPPORTED_ALGOS:
        raise ValueError(f"Unknown algorithm: {algo!r}. Supported: {SUPPORTED_ALGOS}")

    words_checked = 0

    for raw_word in word_iter:
        word = raw_word.strip()
        if not word:
            continue

        words_checked += 1
        if hash_word(word, algo) == target_hash:
            return {"found": True, "password": word, "words_checked": words_checked}

    return {"found": False, "words_checked": words_checked}
