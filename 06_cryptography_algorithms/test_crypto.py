import unittest
from crypto_algorithms import *


class T(unittest.TestCase):
    def test_caesar(self):
        self.assertEqual(caesar("abc XYZ", 3), "def ABC")
        self.assertEqual(caesar(caesar("Hi!", 5), 5, True), "Hi!")
        self.assertIn("attack", caesar_bruteforce(caesar("attack", 7)).values())

    def test_vigenere(self):
        self.assertEqual(vigenere("ATTACKATDAWN", "LEMON"), "LXFOPVEFRNHR")
        self.assertEqual(vigenere("LXFOPVEFRNHR", "LEMON", True), "ATTACKATDAWN")

    def test_rail(self):
        c = rail_fence_encrypt("WEAREDISCOVEREDFLEEATONCE", 3)
        self.assertEqual(c, "WECRLTEERDSOEEFEAOCAIVDEN")
        self.assertEqual(rail_fence_decrypt(c, 3), "WEAREDISCOVEREDFLEEATONCE")

    def test_xor(self):
        self.assertEqual(xor_cipher(xor_cipher(b"data", b"k"), b"k"), b"data")

    def test_primes(self):
        self.assertTrue(is_prime(2**61 - 1))
        self.assertFalse(is_prime(2**61 + 1))

    def test_rsa(self):
        pub, priv = rsa_keygen(512)
        self.assertEqual(rsa_decrypt(rsa_encrypt("hi there", pub), priv), "hi there")
        s = rsa_sign(b"m", priv)
        self.assertTrue(rsa_verify(b"m", s, pub))
        self.assertFalse(rsa_verify(b"x", s, pub))

    def test_dh(self):
        a, A = dh_keypair(); b, B = dh_keypair()
        self.assertEqual(dh_shared(a, B), dh_shared(b, A))


if __name__ == "__main__":
    unittest.main()
