# tests/test_app.py — Integration tests for Flask routes
# Task 9.3

import pytest
from app import app
from cracker import hash_word


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


class TestRoutes:
    """Task 9.3: Integration tests for Flask routes"""

    def test_get_index_returns_200(self, client):
        """Verify GET / returns 200 status code"""
        response = client.get('/')
        assert response.status_code == 200

    def test_get_index_contains_form(self, client):
        """Verify GET / returns HTML with form elements"""
        response = client.get('/')
        html = response.data.decode('utf-8')
        
        assert 'hash' in html.lower()
        assert 'algorithm' in html.lower() or 'algo' in html.lower()
        assert 'crack' in html.lower()

    def test_get_index_includes_algo_info(self, client):
        """Verify GET / includes algorithm information"""
        response = client.get('/')
        html = response.data.decode('utf-8')
        
        # Check for some standard algorithms
        assert 'MD5' in html or 'md5' in html
        assert 'SHA-256' in html or 'sha256' in html
        assert 'CARDS' in html

    def test_get_index_includes_wordlists(self, client):
        """Verify GET / includes wordlist options"""
        response = client.get('/')
        html = response.data.decode('utf-8')
        
        # Should mention wordlists
        assert 'wordlist' in html.lower()

    def test_post_crack_valid_md5_found(self, client):
        """Verify POST /crack with valid MD5 data returns found result"""
        # Create a hash for a word that's in top1000.txt
        target_hash = hash_word("password", "md5")
        
        response = client.post('/crack', data={
            'hash': target_hash,
            'algo': 'md5',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 200
        json_data = response.get_json()
        
        assert json_data['found'] is True
        assert json_data['password'] == 'password'
        assert json_data['algo'] == 'md5'
        assert json_data['words_checked'] > 0

    def test_post_crack_valid_sha256_found(self, client):
        """Verify POST /crack with SHA-256 finds password"""
        target_hash = hash_word("password", "sha256")
        
        response = client.post('/crack', data={
            'hash': target_hash,
            'algo': 'sha256',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 200
        json_data = response.get_json()
        
        assert json_data['found'] is True
        assert json_data['password'] == 'password'

    def test_post_crack_not_found(self, client):
        """Verify POST /crack returns not-found for hash not in wordlist"""
        # Use a hash that won't be in the wordlist
        target_hash = hash_word("veryrandompassword12345", "md5")
        
        response = client.post('/crack', data={
            'hash': target_hash,
            'algo': 'md5',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 200
        json_data = response.get_json()
        
        assert json_data['found'] is False
        assert 'password' not in json_data or json_data['password'] == ''

    def test_post_crack_cards_not_found(self, client):
        """Verify POST /crack with CARDS returns not-found (not an error)"""
        # Generate a CARDS hash with random joker (real-world scenario)
        from cards import generate_final_key, joker
        target_hash = generate_final_key("password", joker_value=joker())
        
        response = client.post('/crack', data={
            'hash': target_hash,
            'algo': 'CARDS',
            'wordlist_name': 'top1000'
        })
        
        # Should return 200, not an error
        assert response.status_code == 200
        json_data = response.get_json()
        
        # Should not find it (different jokers)
        assert json_data['found'] is False
        assert json_data['algo'] == 'CARDS'
        assert json_data['is_cards'] is True

    def test_post_crack_cards_with_fixed_joker_found(self, client):
        """Verify POST /crack with CARDS can find password when using fixed joker"""
        # Generate hash with fixed joker (same as cracker uses)
        target_hash = hash_word("password", "CARDS")
        
        response = client.post('/crack', data={
            'hash': target_hash,
            'algo': 'CARDS',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 200
        json_data = response.get_json()
        
        # Should find it because both use fixed joker
        assert json_data['found'] is True
        assert json_data['password'] == 'password'

    def test_post_crack_missing_hash(self, client):
        """Verify POST /crack returns 400 when hash is missing"""
        response = client.post('/crack', data={
            'algo': 'md5',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 400
        json_data = response.get_json()
        assert 'error' in json_data

    def test_post_crack_empty_hash(self, client):
        """Verify POST /crack returns 400 when hash is empty"""
        response = client.post('/crack', data={
            'hash': '',
            'algo': 'md5',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 400
        json_data = response.get_json()
        assert 'error' in json_data

    def test_post_crack_unsupported_algo(self, client):
        """Verify POST /crack returns 400 for unsupported algorithm"""
        response = client.post('/crack', data={
            'hash': 'somehash',
            'algo': 'invalid_algo',
            'wordlist_name': 'top1000'
        })
        
        assert response.status_code == 400
        json_data = response.get_json()
        assert 'error' in json_data
        assert 'algorithm' in json_data['error'].lower() or 'unsupported' in json_data['error'].lower()

    def test_post_crack_missing_wordlist(self, client):
        """Verify POST /crack returns 400 when no wordlist provided"""
        response = client.post('/crack', data={
            'hash': 'somehash',
            'algo': 'md5'
        })
        
        assert response.status_code == 400
        json_data = response.get_json()
        assert 'error' in json_data

    def test_post_crack_invalid_wordlist(self, client):
        """Verify POST /crack returns 400 for non-existent wordlist"""
        response = client.post('/crack', data={
            'hash': 'somehash',
            'algo': 'md5',
            'wordlist_name': 'nonexistent'
        })
        
        assert response.status_code == 400
        json_data = response.get_json()
        assert 'error' in json_data

    def test_post_crack_with_file_upload(self, client):
        """Verify POST /crack works with file upload"""
        from io import BytesIO
        
        target_hash = hash_word("testword", "md5")
        wordlist_content = b"password\nadmin\ntestword\n"
        
        response = client.post('/crack', data={
            'hash': target_hash,
            'algo': 'md5',
            'file': (BytesIO(wordlist_content), 'custom.txt')
        })
        
        assert response.status_code == 200
        json_data = response.get_json()
        
        assert json_data['found'] is True
        assert json_data['password'] == 'testword'
