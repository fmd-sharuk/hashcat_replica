# 🔓 HashCrack

A web-based hash cracking tool that demonstrates dictionary attacks against multiple hashing algorithms, featuring the custom **CARDS** algorithm.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

- **11 Hashing Algorithms**: MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA3-256, SHA3-512, BLAKE2b, BLAKE2s, and CARDS (Custom)
- **Dictionary Attack**: Brute-force hash cracking using wordlists
- **Bundled Wordlists**: Pre-loaded with common passwords (top1000, extended, numeric)
- **Custom Wordlist Upload**: Upload your own wordlist files
- **Dark Terminal Theme**: Sleek, hacker-style interface
- **Real-time Results**: Instant feedback with password recovery statistics
- **CARDS Algorithm**: Proprietary hashing algorithm featuring:
  - Card-value encoding
  - Prime factorization
  - Pi-digit extraction and mixing
  - Bitwise operations
  - SHA-256 seeded randomization

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/fmd-sharuk/hashcat_replica.git
   cd hashcat_replica
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   ```
   http://localhost:5000
   ```

## 📖 Usage

### Basic Workflow

1. **Enter a hash** - Paste the hash value you want to crack
2. **Select algorithm** - Choose from 11 supported algorithms
3. **Choose wordlist** - Select a pre-loaded wordlist or upload your own
4. **Click "CRACK HASH"** - Watch the magic happen!

### Example Hashes

Try these example hashes (password = "password"):

**MD5:**
```
5f4dcc3b5aa765d61d8327deb882cf99
```

**SHA-256:**
```
5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
```

**CARDS (fixed joker):**
```
03912dddab87f61b81ffeba0d741564ad0b3b8621ad0cac2be84a05be7afd641
```

See [EXAMPLE_HASHES.md](EXAMPLE_HASHES.md) for more examples.

## 🧪 Testing

Run the comprehensive test suite:

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test categories
python -m pytest tests/test_cracker.py -v      # Unit tests
python -m pytest tests/test_app.py -v          # Integration tests
python -m pytest tests/test_properties.py -v   # Property-based tests
```

**Test Coverage:**
- 39 total tests
- 16 unit tests
- 15 integration tests
- 8 property-based tests (100 iterations each)

## 🎨 Project Structure

```
hashcrack/
├── app.py                      # Flask application
├── cards.py                    # CARDS algorithm implementation
├── cracker.py                  # Hash cracking logic
├── requirements.txt            # Python dependencies
├── generate_example_hashes.py  # Hash generation utility
├── EXAMPLE_HASHES.md          # Example hashes reference
├── wordlists/                  # Bundled wordlists
│   ├── top1000.txt            # Top 1000 common passwords
│   ├── extended.txt           # ~5000 common passwords
│   └── numeric.txt            # Numeric patterns (0000-9999, years, PINs)
├── templates/                  # HTML templates
│   └── index.html             # Main page
├── static/                     # Static assets
│   ├── style.css              # Dark terminal theme
│   └── crack.js               # Frontend logic
└── tests/                      # Test suite
    ├── test_cracker.py        # Unit tests
    ├── test_app.py            # Integration tests
    ├── test_properties.py     # Property-based tests
    └── README.md              # Test documentation
```

## 🔐 CARDS Algorithm

The **CARDS** (Custom Algorithm for Robust Data Security) hashing algorithm is a proprietary implementation featuring:

### Algorithm Steps

1. **Card Encoding** - Non-linear encoding of character values
2. **SHA-256 Seeding** - Deterministic randomization using SHA-256
3. **Shuffle Operation** - Fisher-Yates shuffle with seeded RNG
4. **Prime Factorization** - Cryptographic prime number generation
5. **Pi-Digit Extraction** - High-precision pi computation and mixing
6. **Bitwise Operations** - XOR and NOT operations for diffusion
7. **Final Hashing** - SHA-256 finalization

### Fair Testing

In this demonstration, CARDS is tested under the same conditions as standard algorithms:
- **Fixed empty joker** (no salt advantage)
- **Same wordlists** as other algorithms
- **Same dictionary attack** methodology

Despite these fair conditions, CARDS demonstrates resistance to dictionary attacks through its algorithmic complexity.

### Real-World Usage

In production, CARDS uses a **random joker value** (similar to a salt), making it resistant to:
- Dictionary attacks
- Rainbow table attacks
- Pre-computed hash attacks

## 📊 Supported Algorithms

| Algorithm | Output Length | Type |
|-----------|---------------|------|
| MD5 | 32 hex chars | Cryptographic (deprecated) |
| SHA-1 | 40 hex chars | Cryptographic (deprecated) |
| SHA-224 | 56 hex chars | Cryptographic |
| SHA-256 | 64 hex chars | Cryptographic |
| SHA-384 | 96 hex chars | Cryptographic |
| SHA-512 | 128 hex chars | Cryptographic |
| SHA3-256 | 64 hex chars | Cryptographic (SHA-3) |
| SHA3-512 | 128 hex chars | Cryptographic (SHA-3) |
| BLAKE2b | 128 hex chars | Cryptographic |
| BLAKE2s | 64 hex chars | Cryptographic |
| **CARDS** | 64 hex chars | **Custom** |

## ⚠️ Disclaimer

**Educational Purpose Only**

This tool is designed for:
- Educational demonstrations
- Security research
- Password strength testing
- Algorithm comparison

**Do NOT use this tool to:**
- Crack passwords without authorization
- Access systems you don't own
- Violate any laws or regulations

The authors are not responsible for misuse of this software.

## 🛠️ Development

### Generate Example Hashes

```bash
python generate_example_hashes.py
```

### Add Custom Wordlists

Place `.txt` files in the `wordlists/` directory (one password per line).

### Modify CARDS Algorithm

Edit `cards.py` to customize the CARDS algorithm parameters.

## 📝 Dependencies

- **Flask** - Web framework
- **sympy** - Prime number generation
- **pytest** - Testing framework
- **hypothesis** - Property-based testing

See [requirements.txt](requirements.txt) for full dependency list.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

Created as a demonstration of hash cracking techniques and custom cryptographic algorithm implementation.

## 🙏 Acknowledgments

- Inspired by tools like Hashcat and John the Ripper
- Built with Flask and modern web technologies
- CARDS algorithm designed to demonstrate custom cryptographic implementations

## 📧 Contact

For questions, suggestions, or security concerns, please open an issue on GitHub.

---

**⚡ Happy Hacking! ⚡**
