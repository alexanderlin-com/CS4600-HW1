import sys

def normalize(text):
    return ''.join([c.lower() for c in text if c.isalpha()])

def vigenere_encrypt(plaintext, key):
    ciphertext = []
    key = key.lower()
    key_len = len(key)
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            p = ord(char.lower()) - ord('a')
            k = ord(key[key_index % key_len]) - ord('a')
            c = (p + k) % 26
            ciphertext.append(chr(c + ord('a')))
            key_index += 1
        else:
            ciphertext.append(char)
    return ''.join(ciphertext)

def vigenere_decrypt(ciphertext, key):
    plaintext = []
    key = key.lower()
    key_len = len(key)
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            c = ord(char.lower()) - ord('a')
            k = ord(key[key_index % key_len]) - ord('a')
            p = (c - k + 26) % 26
            plaintext.append(chr(p + ord('a')))
            key_index += 1
        else:
            plaintext.append(char)
    return ''.join(plaintext)

if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("Usage: python3 vigenere.py <key> <plaintext>")
        sys.exit(1)

    key = sys.argv[1]
    plaintext = sys.argv[2]

    ciphertext = vigenere_encrypt(plaintext, key)
    decrypted = vigenere_decrypt(ciphertext, key)

    print(f"Ciphertext: {ciphertext}")
    print(f"Decrypted:  {decrypted}")
