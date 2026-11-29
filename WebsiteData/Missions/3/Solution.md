# Mission 3
## Cipher used
Repeating key XOR (similar to vigenere)
## Key
00100110 01001110 11110110 11101110 10011110 10100110 11010110
### Keyphrase:
"keyword" in ASCII then revered
## Encrypting and decrypting:
See [decrypt.py](./decrypt.py)
## Breaking:
Similar method to a vigenere, once keylength is estimated, take every nth byte and brute force 256 byte possibilities and score by letter frequencies.
See [break.py](./break.py)