# tests/test_cracker.py — Unit tests for hash_word and crack functions
# Task 9.1 and 9.2

import pytest
from cracker import hash_word, crack, CARDS_JOKER


class TestHashWord:
    """Task 9.1: Unit tests for hash_word function"""

    def test_md5_correct_output(self):
        """Verify MD5 produces correct hex output"""
        result = hash_word("password", "md5")
        assert result == "5f4dcc3b5aa765d61d8327deb882cf99"
        assert len(result) == 32

    def test_sha256_correct_output(self):
        """Verify SHA-256 produces correct hex output"""
        result = hash_word("password", "sha256")
        assert result == "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"
        assert len(result) == 64

    def test_sha512_correct_output(self):
        """Verify SHA-512 produces correct hex output"""
        result = hash_word("password", "sha512")
        expected = "b109f3bbbc244eb82441917ed06d618b9008dd09b3befd1b5e07394c706a8bb980b1d7785e5976ec049b46df5f1326af5a2ea6d103fd07c95385ffab0cacbc86"
        assert result == expected
        assert len(result) == 128

    def test_cards_returns_64_char_hex(self):
        """Verify CARDS returns a 64-character hex string with fixed joker"""
        result = hash_word("password", "CARDS")
        assert len(result) == 64
        # Verify it's a valid hex string
        assert all(c in "0123456789abcdef" for c in result)

    def test_cards_deterministic_with_fixed_joker(self):
        """Verify CARDS produces same output with fixed joker"""
        result1 = hash_word("test", "CARDS")
        result2 = hash_word("test", "CARDS")
        assert result1 == result2

    def test_unknown_algo_raises_value_error(self):
        """Verify ValueError is raised for unknown algorithm"""
        with pytest.raises(ValueError, match="Unknown algorithm"):
            hash_word("password", "unknown_algo")

    def test_unknown_algo_error_message(self):
        """Verify error message includes the unknown algorithm name"""
        with pytest.raises(ValueError, match="'invalid_hash'"):
            hash_word("password", "invalid_hash")


class TestCrack:
    """Task 9.2: Unit tests for crack function"""

    def test_crack_found_case(self):
        """Verify crack returns found result when password is in wordlist"""
        target = hash_word("secret", "md5")
        wordlist = ["password", "admin", "secret", "test"]
        result = crack(target, "md5", wordlist)
        
        assert result["found"] is True
        assert result["password"] == "secret"
        assert result["words_checked"] == 3

    def test_crack_not_found_case(self):
        """Verify crack returns not-found when password is not in wordlist"""
        target = hash_word("notinlist", "sha256")
        wordlist = ["password", "admin", "test"]
        result = crack(target, "sha256", wordlist)
        
        assert result["found"] is False
        assert "password" not in result
        assert result["words_checked"] == 3

    def test_crack_whitespace_padded_word(self):
        """Verify crack finds match even with whitespace-padded words in wordlist"""
        target = hash_word("password", "md5")
        wordlist = ["  password  ", "admin", "test"]
        result = crack(target, "md5", wordlist)
        
        assert result["found"] is True
        assert result["password"] == "password"
        assert result["words_checked"] == 1

    def test_crack_whitespace_leading(self):
        """Verify crack strips leading whitespace"""
        target = hash_word("test", "sha256")
        wordlist = ["   test"]
        result = crack(target, "sha256", wordlist)
        
        assert result["found"] is True
        assert result["password"] == "test"

    def test_crack_whitespace_trailing(self):
        """Verify crack strips trailing whitespace"""
        target = hash_word("admin", "md5")
        wordlist = ["admin   \n"]
        result = crack(target, "md5", wordlist)
        
        assert result["found"] is True
        assert result["password"] == "admin"

    def test_crack_cards_not_found_random_joker(self):
        """Verify CARDS hash generated with random joker won't match fixed-joker crack attempt"""
        from cards import generate_final_key, joker
        
        # Generate a CARDS hash with a random joker (simulating real-world CARDS hash)
        random_joker = joker()
        target = generate_final_key("password", joker_value=random_joker)
        
        # Try to crack it with the fixed joker (what the cracker uses)
        wordlist = ["password", "admin", "test"]
        result = crack(target, "CARDS", wordlist)
        
        # Should NOT find it because jokers don't match
        assert result["found"] is False
        assert result["words_checked"] == 3

    def test_crack_cards_found_with_fixed_joker(self):
        """Verify CARDS can be cracked when hash was generated with same fixed joker"""
        # Generate hash with fixed joker (same as cracker uses)
        target = hash_word("password", "CARDS")
        wordlist = ["password", "admin", "test"]
        result = crack(target, "CARDS", wordlist)
        
        # Should find it because both use CARDS_JOKER
        assert result["found"] is True
        assert result["password"] == "password"

    def test_crack_empty_lines_skipped(self):
        """Verify crack skips empty lines in wordlist"""
        target = hash_word("test", "md5")
        wordlist = ["", "  ", "\n", "test"]
        result = crack(target, "md5", wordlist)
        
        assert result["found"] is True
        assert result["password"] == "test"
        # Empty lines should not be counted
        assert result["words_checked"] == 1

    def test_crack_unknown_algo_raises(self):
        """Verify crack raises ValueError for unknown algorithm"""
        with pytest.raises(ValueError, match="Unknown algorithm"):
            crack("somehash", "unknown", ["password"])
