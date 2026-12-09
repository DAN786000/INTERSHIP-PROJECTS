"""Educational implementations of classic and public-key cryptography.
NOT for real-world use: these are for learning how the algorithms work."""
import secrets
import string

ALPHA = string.ascii_lowercase


# ---------- Classical ciphers ----------
def caesar(text, shift, decrypt=False):
    shift = -shift if decrypt else shift
    out = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)


def caesar_bruteforce(ciphertext):
    return {s: caesar(ciphertext, s, decrypt=True) for s in range(26)}


def vigenere(text, key, decrypt=False):
    key = [ALPHA.index(k) for k in key.lower() if k.isalpha()]
    out, i = [], 0
    for ch in text:
        if ch.isalpha():
            k = -key[i % len(key)] if decrypt else key[i % len(key)]
            base = ord('A') if ch.isupper() else ord('a')
            out.append(chr((ord(ch) - base + k) % 26 + base))
            i += 1
        else:
            out.append(ch)
    return "".join(out)


def rail_fence_encrypt(text, rails):
    fence = [[] for _ in range(rails)]
    r, step = 0, 1
    for ch in text:
        fence[r].append(ch)
        if r == 0:
            step = 1
        elif r == rails - 1:
            step = -1
        r += step
    return "".join("".join(row) for row in fence)


def rail_fence_decrypt(text, rails):
    pattern, r, step = [], 0, 1
    for _ in text:
        pattern.append(r)
        if r == 0:
            step = 1
        elif r == rails - 1:
            step = -1
        r += step
    order = sorted(range(len(text)), key=lambda i: pattern[i])
    out = [""] * len(text)
    for ch, pos in zip(text, order):
        out[pos] = ch
    return "".join(out)


def xor_cipher(data: bytes, key: bytes) -> bytes:
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


# ---------- Public-key: RSA ----------
def is_prime(n, rounds=40):
    """Miller-Rabin primality test."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def gen_prime(bits):
    while True:
        c = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c):
            return c


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def modinv(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("no modular inverse")
    return x % m


def rsa_keygen(bits=512, e=65537):
    while True:
        p, q = gen_prime(bits // 2), gen_prime(bits // 2)
        if p == q:
            continue
        phi = (p - 1) * (q - 1)
        if egcd(e, phi)[0] == 1:
            break
    n = p * q
    return (e, n), (modinv(e, phi), n)


def rsa_encrypt(message: str, pub):
    e, n = pub
    m = int.from_bytes(message.encode(), "big")
    if m >= n:
        raise ValueError("message too long for key size (textbook RSA)")
    return pow(m, e, n)


def rsa_decrypt(cipher: int, priv):
    d, n = priv
    m = pow(cipher, d, n)
    return m.to_bytes((m.bit_length() + 7) // 8, "big").decode()


def rsa_sign(message: bytes, priv):
    import hashlib
    d, n = priv
    h = int.from_bytes(hashlib.sha256(message).digest(), "big") % n
    return pow(h, d, n)


def rsa_verify(message: bytes, sig, pub):
    import hashlib
    e, n = pub
    h = int.from_bytes(hashlib.sha256(message).digest(), "big") % n
    return pow(sig, e, n) == h


# ---------- Key exchange: Diffie-Hellman ----------
# RFC 3526 group 14 (2048-bit MODP) prime, generator 2
DH_P = int(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74"
    "020BBEA63B139B22514A08798E3404DDEF9519B3CD3A431B302B0A6DF25F1437"
    "4FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED"
    "EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF05"
    "98DA48361C55D39A69163FA8FD24CF5F83655D23DCA3AD961C62F356208552BB"
    "9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B"
    "E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF695581718"
    "3995497CEA956AE515D2261898FA051015728E5A8AACAA68FFFFFFFFFFFFFFFF", 16)
DH_G = 2


def dh_keypair():
    priv = secrets.randbelow(DH_P - 2) + 2
    return priv, pow(DH_G, priv, DH_P)


def dh_shared(my_priv, their_pub):
    return pow(their_pub, my_priv, DH_P)


if __name__ == "__main__":
    print("== Caesar ==")
    c = caesar("Hello, World!", 3)
    print(c, "->", caesar(c, 3, decrypt=True))
    print("== Vigenere ==")
    c = vigenere("Attack at dawn", "lemon")
    print(c, "->", vigenere(c, "lemon", decrypt=True))
    print("== Rail fence ==")
    c = rail_fence_encrypt("WEAREDISCOVEREDFLEEATONCE", 3)
    print(c, "->", rail_fence_decrypt(c, 3))
    print("== RSA ==")
    pub, priv = rsa_keygen(512)
    ct = rsa_encrypt("secret", pub)
    print("cipher:", hex(ct)[:40], "...", "->", rsa_decrypt(ct, priv))
    sig = rsa_sign(b"hello", priv)
    print("signature valid:", rsa_verify(b"hello", sig, pub),
          "| tampered:", rsa_verify(b"hellp", sig, pub))
    print("== Diffie-Hellman ==")
    a_priv, a_pub = dh_keypair()
    b_priv, b_pub = dh_keypair()
    print("shared secrets match:",
          dh_shared(a_priv, b_pub) == dh_shared(b_priv, a_pub))
