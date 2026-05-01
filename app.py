# app.py — Flask application entry point
# Defines GET / (render index.html) and POST /crack (validate, crack, return JSON)

import os

from flask import Flask, render_template, request, jsonify

from cracker import crack, ALGO_INFO, SUPPORTED_ALGOS

app = Flask(__name__)

# 50 MB upload limit
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

WORDLISTS_DIR = os.path.join(os.path.dirname(__file__), 'wordlists')


def _count_words(filepath: str) -> int:
    """Return the number of non-empty lines in a wordlist file."""
    count = 0
    with open(filepath, encoding='utf-8', errors='ignore') as f:
        for line in f:
            if line.strip():
                count += 1
    return count


# ---------------------------------------------------------------------------
# Task 5.1 — GET /
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    """Render the main page with algo info and available wordlists."""
    wordlists = []
    if os.path.isdir(WORDLISTS_DIR):
        for filename in sorted(os.listdir(WORDLISTS_DIR)):
            if filename.endswith('.txt'):
                filepath = os.path.join(WORDLISTS_DIR, filename)
                name = filename[:-4]  # strip .txt
                display_name = name.replace('_', ' ').replace('-', ' ').title()
                word_count = _count_words(filepath)
                wordlists.append({
                    'name': name,
                    'display_name': display_name,
                    'word_count': word_count,
                })

    return render_template('index.html', algo_info=ALGO_INFO, wordlists=wordlists)


# ---------------------------------------------------------------------------
# Task 5.2 — POST /crack
# ---------------------------------------------------------------------------

@app.route('/crack', methods=['POST'])
def crack_route():
    """Accept form data, validate, crack, return JSON result."""
    target_hash = request.form.get('hash', '').strip()
    algo = request.form.get('algo', '').strip()
    wordlist_name = request.form.get('wordlist_name', '').strip()
    uploaded_file = request.files.get('file')

    # --- Validation ---
    if not target_hash:
        return jsonify({'error': 'Hash is required.'}), 400

    if algo not in SUPPORTED_ALGOS:
        return jsonify({'error': f'Unsupported algorithm: {algo!r}.'}), 400

    has_wordlist = bool(wordlist_name)
    has_file = uploaded_file is not None and uploaded_file.filename

    if has_wordlist and has_file:
        return jsonify({'error': 'Provide either a wordlist name or a file upload, not both.'}), 400

    if not has_wordlist and not has_file:
        return jsonify({'error': 'A wordlist name or file upload is required.'}), 400

    # --- Build word iterator ---
    if has_wordlist:
        # Prevent path traversal
        safe_name = os.path.basename(wordlist_name)
        wordlist_path = os.path.join(WORDLISTS_DIR, safe_name + '.txt')
        if not os.path.isfile(wordlist_path):
            return jsonify({'error': f'Wordlist {safe_name!r} not found.'}), 400
        with open(wordlist_path, encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        wordlist_label = safe_name
    else:
        raw_bytes = uploaded_file.read()
        lines = raw_bytes.decode('utf-8', errors='ignore').splitlines(keepends=True)
        wordlist_label = uploaded_file.filename or 'uploaded file'

    # --- Crack ---
    result = crack(target_hash, algo, lines)

    is_cards = (algo == 'CARDS')

    return jsonify({
        'found': result['found'],
        'password': result.get('password', ''),
        'words_checked': result['words_checked'],
        'algo': algo,
        'wordlist': wordlist_label,
        'is_cards': is_cards,
    })


if __name__ == "__main__":
    app.run(debug=True)
