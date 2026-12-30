# Educational demonstration only; do not use these small values in practice.
p, q, e = 61, 53, 17
n = p * q
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
message = 65
cipher = pow(message, e, n)
plain = pow(cipher, d, n)
print("Public key:", (e, n))
print("Private exponent:", d)
print("Ciphertext:", cipher)
print("Decrypted integer:", plain)
