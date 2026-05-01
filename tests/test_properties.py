# tests/test_properties.py — Property-based tests using Hypothesis
# Tasks 9.4, 9.5, 9.6, 9.7

import pytest
from hypothesis import given, settings, strategies as st
from cracker import hash_word, crack, SUPPORTED_ALGOS, CARDS_JOKER


# Standard algorithms (excluding CARDS for round-trip tests)
STANDARD_ALGOS = SUPPORTED_ALGOS - {"CARDS"}


class TestPropertyBasedTests:
    """Property-based tests for HashCrack application"""

    @given(
        word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50),
        algo=st.sampled_from(sorted(STANDARD_ALGOS))
    )
    @settings(max_examples=100)
    def test_crack_round_trip(self, word, algo):
        """
        Task 9.4: Property test — hash-then-compare round trip
        
        **Validates: Requirements 5**
        
        Feature: hashcrack-website, Property 1: hash-then-compare round trip
        
        For any printable word and any standard algorithm,
        crack(hash_word(w, algo), algo, [w])["found"] == True
        
        Note: Excludes whitespace-only words since crack() skips empty lines after stripping
        """
        # Hash the word
        target_hash = hash_word(word, algo)
        
        # Try to crack it with a wordlist containing the word
        result = crack(target_hash, algo, [word])
        
        # Should always find it
        assert result["found"] is True, f"Failed to crack {algo} hash for word: {word!r}"
        assert result["password"] == word
        assert result["words_checked"] == 1

    @given(
        word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50),
        leading_ws=st.text(st.sampled_from([' ', '\t', '\n']), min_size=0, max_size=5),
        trailing_ws=st.text(st.sampled_from([' ', '\t', '\n']), min_size=0, max_size=5),
        algo=st.sampled_from(sorted(STANDARD_ALGOS))
    )
    @settings(max_examples=100)
    def test_whitespace_strip(self, word, leading_ws, trailing_ws, algo):
        """
        Task 9.5: Property test — whitespace stripping
        
        **Validates: Requirements 5.4**
        
        Feature: hashcrack-website, Property 2: whitespace stripping
        
        For any word with random leading/trailing whitespace,
        crack still finds the match
        
        Note: Excludes whitespace-only words since crack() skips empty lines after stripping
        """
        # Hash the clean word
        target_hash = hash_word(word, algo)
        
        # Create wordlist entry with whitespace
        padded_word = leading_ws + word + trailing_ws
        
        # Try to crack it
        result = crack(target_hash, algo, [padded_word])
        
        # Should find it despite whitespace
        assert result["found"] is True, f"Failed to find {word!r} with whitespace padding"
        assert result["password"] == word
        assert result["words_checked"] == 1

    @given(
        word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50)
    )
    @settings(max_examples=100)
    def test_cards_fixed_joker_deterministic(self, word):
        """
        Task 9.6: Property test — CARDS fixed-joker determinism
        
        **Validates: Requirements 7**
        
        Feature: hashcrack-website, Property 3: CARDS fixed-joker determinism
        
        For any word w, calling hash_word(w, "CARDS") twice always returns
        the same value — confirming fixed joker makes it deterministic
        
        Note: Excludes whitespace-only words for consistency
        """
        # Hash the word twice with CARDS
        hash1 = hash_word(word, "CARDS")
        hash2 = hash_word(word, "CARDS")
        
        # Should be identical (deterministic with fixed joker)
        assert hash1 == hash2, f"CARDS hash not deterministic for word: {word!r}"
        
        # Verify it's a valid 64-char hex string
        assert len(hash1) == 64
        assert all(c in "0123456789abcdef" for c in hash1)

    @given(
        target_word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=20),
        wordlist=st.lists(
            st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=20),
            min_size=1,
            max_size=50
        ),
        algo=st.sampled_from(sorted(STANDARD_ALGOS))
    )
    @settings(max_examples=100)
    def test_exhausted_wordlist_not_found(self, target_word, wordlist, algo):
        """
        Task 9.7: Property test — exhausted wordlist returns not-found
        
        **Validates: Requirements 5.3**
        
        Feature: hashcrack-website, Property 4: exhausted wordlist returns not-found
        
        For any wordlist where no word hashes to the target,
        crack() returns found=False
        
        Note: Excludes whitespace-only words for consistency
        """
        # Ensure target_word is NOT in the wordlist
        # Filter out the target word and any that might hash to the same value
        target_hash = hash_word(target_word, algo)
        filtered_wordlist = [w for w in wordlist if w != target_word]
        
        # Also filter out any words that happen to hash to the same value (collision)
        filtered_wordlist = [w for w in filtered_wordlist if hash_word(w, algo) != target_hash]
        
        # If we have no words left, add a dummy word that definitely won't match
        if not filtered_wordlist:
            filtered_wordlist = ["definitely_not_the_target_word_12345"]
        
        # Try to crack with wordlist that doesn't contain the target
        result = crack(target_hash, algo, filtered_wordlist)
        
        # Should not find it
        assert result["found"] is False, f"Unexpectedly found password in wordlist that shouldn't contain it"
        assert result["words_checked"] == len([w for w in filtered_wordlist if w.strip()])


class TestPropertyEdgeCases:
    """Additional property tests for edge cases"""

    @given(
        word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50)
    )
    @settings(max_examples=100)
    def test_cards_different_from_standard_algos(self, word):
        """
        Verify CARDS produces different output than standard algorithms
        (demonstrates it's truly a different algorithm)
        """
        cards_hash = hash_word(word, "CARDS")
        md5_hash = hash_word(word, "md5")
        sha256_hash = hash_word(word, "sha256")
        
        # CARDS should produce different output
        assert cards_hash != md5_hash
        assert cards_hash != sha256_hash

    @given(
        word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50),
        algo=st.sampled_from(sorted(STANDARD_ALGOS))
    )
    @settings(max_examples=100)
    def test_hash_output_is_hex(self, word, algo):
        """
        Verify all hash outputs are valid hexadecimal strings
        """
        result = hash_word(word, algo)
        
        # Should be a hex string
        assert all(c in "0123456789abcdef" for c in result)
        
        # Should have expected length for the algorithm
        from cracker import ALGO_INFO
        expected_length = ALGO_INFO[algo]["hex_length"]
        assert len(result) == expected_length

    @given(
        word=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50),
        algo=st.sampled_from(sorted(STANDARD_ALGOS))
    )
    @settings(max_examples=100)
    def test_same_word_same_hash(self, word, algo):
        """
        Verify hashing the same word multiple times produces the same hash
        (determinism for standard algorithms)
        """
        hash1 = hash_word(word, algo)
        hash2 = hash_word(word, algo)
        hash3 = hash_word(word, algo)
        
        assert hash1 == hash2 == hash3

    @given(
        word1=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50),
        word2=st.text(st.characters(min_codepoint=33, max_codepoint=126), min_size=1, max_size=50),
        algo=st.sampled_from(sorted(STANDARD_ALGOS))
    )
    @settings(max_examples=100)
    def test_different_words_different_hashes(self, word1, word2, algo):
        """
        Verify different words produce different hashes
        (collision resistance - though collisions are theoretically possible)
        """
        # Only test when words are actually different
        if word1 != word2:
            hash1 = hash_word(word1, algo)
            hash2 = hash_word(word2, algo)
            
            # In practice, different inputs should produce different hashes
            # (collisions are extremely rare for cryptographic hash functions)
            assert hash1 != hash2
