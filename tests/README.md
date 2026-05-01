# HashCrack Test Suite

This directory contains comprehensive tests for the HashCrack application.

## Test Files

### `test_cracker.py` - Unit Tests for Core Functionality
Tests for the `hash_word()` and `crack()` functions in `cracker.py`.

**Coverage:**
- Hash generation for MD5, SHA-256, SHA-512
- CARDS algorithm with fixed joker (deterministic)
- Error handling for unknown algorithms
- Password cracking (found/not-found cases)
- Whitespace handling in wordlists
- CARDS cracking behavior (random vs fixed joker)
- Empty line handling

**Tests:** 16 unit tests

### `test_app.py` - Integration Tests for Flask Routes
Tests for the Flask application routes and endpoints.

**Coverage:**
- `GET /` route (index page rendering)
- `POST /crack` route with various inputs
- Form validation (missing/empty fields)
- Algorithm validation
- Wordlist selection (pre-loaded and file upload)
- CARDS algorithm handling
- Error responses

**Tests:** 15 integration tests

### `test_properties.py` - Property-Based Tests
Property-based tests using Hypothesis to verify universal properties across many inputs.

**Required Properties (Tasks 9.4-9.7):**
1. **Hash-then-compare round trip** - For any word and standard algorithm, hashing then cracking with that word succeeds
2. **Whitespace stripping** - Words with leading/trailing whitespace are still found
3. **CARDS fixed-joker determinism** - CARDS produces same hash with fixed joker
4. **Exhausted wordlist returns not-found** - When no word matches, crack returns found=False

**Additional Edge Case Tests:**
- CARDS differs from standard algorithms
- Hash outputs are valid hexadecimal
- Same word produces same hash (determinism)
- Different words produce different hashes (collision resistance)

**Tests:** 8 property-based tests (100 iterations each)

## Running Tests

### Run all tests:
```bash
python -m pytest tests/
```

### Run specific test file:
```bash
python -m pytest tests/test_cracker.py
python -m pytest tests/test_app.py
python -m pytest tests/test_properties.py
```

### Run with verbose output:
```bash
python -m pytest tests/ -v
```

### Run property-based tests only:
```bash
python -m pytest tests/test_properties.py -v
```

## Test Statistics

- **Total Tests:** 39
- **Unit Tests:** 16
- **Integration Tests:** 15
- **Property-Based Tests:** 8
- **Property Test Iterations:** 100 per test (800 total property test cases)

## Requirements Validation

All tests validate requirements from the spec:

- **Requirement 5:** Dictionary attack execution (validated by round-trip and exhausted wordlist properties)
- **Requirement 5.4:** Whitespace stripping (validated by whitespace property test)
- **Requirement 7:** CARDS uncrackability demonstration (validated by CARDS determinism and joker tests)

## Notes

- Property-based tests exclude whitespace-only words since `crack()` skips empty lines after stripping
- CARDS tests verify both deterministic behavior (with fixed joker) and uncrackability (with random joker)
- All tests use the actual CARDS algorithm implementation (no mocks)
- Integration tests use the Flask test client for realistic request/response testing
