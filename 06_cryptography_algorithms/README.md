# Cryptography Algorithms Implementation

Educational, from-scratch implementations (standard library only):

| Category | Algorithms |
|---|---|
| Classical | Caesar (+ brute force), Vigenère, Rail Fence, repeating-key XOR |
| Public key | RSA (Miller-Rabin prime generation, extended Euclid, sign/verify with SHA-256) |
| Key exchange | Diffie-Hellman (RFC 3526 2048-bit group) |

## Run
```
python crypto_algorithms.py   # demo of everything
python test_crypto.py         # unit tests
```

## Ideas to extend
- Implement AES-128 (SubBytes, ShiftRows, MixColumns) and compare with `cryptography` library output
- Add frequency analysis to break Vigenère
- Add OAEP padding to RSA and show why textbook RSA is insecure

**Warning:** textbook RSA and classical ciphers are insecure. Use vetted libraries in real systems.
