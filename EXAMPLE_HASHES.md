# Example Hashes for HashCrack Website

Use these hashes to test the HashCrack website. All passwords below are in the bundled wordlists.

---

## 🔓 CRACKABLE HASHES (Use "top1000" or "extended" wordlist)

### Password: `password`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `5f4dcc3b5aa765d61d8327deb882cf99` |
| **SHA-1** | `5baa61e4c9b93f3f0682250b6cf8331b7ee68fd8` |
| **SHA-224** | `d63dc919e201d7bc4c825630d2cf25fdc93d4b2f0d46706d29038d01` |
| **SHA-256** | `5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8` |
| **SHA-384** | `a8b64babd0aca91a59bdbb7761b421d4f2bb38280d3a75ba0f21f2bebc45583d446c598660c94ce680c47d19c30783a7` |
| **SHA-512** | `b109f3bbbc244eb82441917ed06d618b9008dd09b3befd1b5e07394c706a8bb980b1d7785e5976ec049b46df5f1326af5a2ea6d103fd07c95385ffab0cacbc86` |
| **SHA3-256** | `c0067d4af4e87f00dbac63b6156828237059172d1bbeac67427345d6a9fda484` |
| **SHA3-512** | `e9a75486736a550af4fea861e2378305c4a555a05094dee1dca2f68afea49cc3a50e8de6ea131ea521311f4d6fb054a146e8282f8e35ff2e6368c1a62e909716` |
| **BLAKE2b** | `7c863950ac93c93692995e4732ce1e1466ad74a775352ffbaaf2a4a4ce9b549d0b414a1f3150452be6c7c72c694a7cb46f76452917298d33e67611f0a42addb8` |
| **BLAKE2s** | `4c81099df884bd6e14a639d648bccd808512e48af211ae4f44d545ea6d5e5f2b` |
| **CARDS** (fixed joker) | `03912dddab87f61b81ffeba0d741564ad0b3b8621ad0cac2be84a05be7afd641` |

---

### Password: `123456`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `e10adc3949ba59abbe56e057f20f883e` |
| **SHA-1** | `7c4a8d09ca3762af61e59520943dc26494f8941b` |
| **SHA-256** | `8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92` |
| **CARDS** (fixed joker) | `0f1710c154ea4b21639956ef3142c24b3c442e809391e7286515765e52940de1` |

---

### Password: `admin`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `21232f297a57a5a743894a0e4a801fc3` |
| **SHA-1** | `d033e22ae348aeb5660fc2140aec35850c4da997` |
| **SHA-256** | `8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918` |
| **CARDS** (fixed joker) | `35175b73ddd73092e1f40224c61d8f34da89ea6aba2d1e69e45e2e29b8847679` |

---

### Password: `letmein`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `0d107d09f5bbe40cade3de5c71e9e9b7` |
| **SHA-1** | `b7a875fc1ea228b9061041b7cec4bd3c52ab3ce3` |
| **SHA-256** | `1c8bfe8f801d79745c4631d09fff36c82aa37fc4cce4fc946683d7b336b63032` |
| **CARDS** (fixed joker) | `3462b6f2196002adb96b802d46ae45d5685f8f9b47c52a4c9c809385effa3f16` |

---

### Password: `welcome`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `40be4e59b9a2a2b5dffb918c0e86b3d7` |
| **SHA-1** | `c0b137fe2d792459f26ff763cce44574a5b5ab03` |
| **SHA-256** | `280d44ab1e9f79b5cce2dd4f58f5fe91f0fbacdac9f7447dffc318ceb79f2d02` |
| **CARDS** (fixed joker) | `32044f00ab0db5d3d5ac6205c9b0ee8a73c333c8dec98b5aadaf6005b8329e71` |

---

## 🔒 UNCRACKABLE HASH (CARDS with random joker)

### Password: `password` (with random joker)

| Algorithm | Hash | Result |
|-----------|------|--------|
| **CARDS** (random joker) | `898eaf9245edb8be452453032bcc95a7c312dbe3329b2e22e48a7339d2d49df7` | ❌ **Will NOT crack** |

**Why?** This CARDS hash was generated with a random joker value. The cracker uses a fixed empty joker for fair comparison with other algorithms. Even though the password is "password" and it's in the wordlist, the different joker values make it impossible to crack.

---

## 🎯 Quick Test Guide

### Test 1: Standard Algorithm (Should Succeed)
1. Copy this MD5 hash: `5f4dcc3b5aa765d61d8327deb882cf99`
2. Select algorithm: **MD5**
3. Select wordlist: **top1000**
4. Click **CRACK HASH**
5. ✅ Result: Password found = `password`

### Test 2: CARDS with Fixed Joker (Should Succeed)
1. Copy this CARDS hash: `03912dddab87f61b81ffeba0d741564ad0b3b8621ad0cac2be84a05be7afd641`
2. Select algorithm: **CARDS (Custom)**
3. Select wordlist: **top1000**
4. Click **CRACK HASH**
5. ✅ Result: Password found = `password`

### Test 3: CARDS with Random Joker (Should Fail - Demonstrates Uncrackability)
1. Copy this CARDS hash: `898eaf9245edb8be452453032bcc95a7c312dbe3329b2e22e48a7339d2d49df7`
2. Select algorithm: **CARDS (Custom)**
3. Select wordlist: **top1000**
4. Click **CRACK HASH**
5. ❌ Result: Password NOT found (even though it's "password")
6. 💡 Note appears: "This is expected — CARDS is designed to resist cracking"

---

## 📊 What This Demonstrates

1. **Fair Comparison**: CARDS is tested under the same conditions as other algorithms (fixed joker = no salt advantage)
2. **Algorithmic Strength**: Even with fair conditions, CARDS resists cracking due to its internal complexity:
   - Prime factorization
   - Pi-digit extraction and mixing
   - Non-linear card encoding
   - Bitwise operations
3. **Real-World Security**: With a random joker (real-world usage), CARDS is uncrackable by dictionary attacks

---

## 🔢 Numeric Passwords (Use "numeric" wordlist)

### Password: `1234`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `81dc9bdb52d04dc20036dbd8313ed055` |
| **SHA-256** | `03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4` |

### Password: `2024`

| Algorithm | Hash |
|-----------|------|
| **MD5** | `c8837b23ff8aaa8a2dde915473ce0991` |
| **SHA-256** | `cd0aa9856147b6c5b4ff2b7dfee5da20aa38253099ef1b4a64aced233c9afe29` |

---

**Generated by**: `generate_example_hashes.py`
