# Mission 4
## Cipher used
Rolling XOR (somewhat similar to autokey?), see [casefiles.md](./casefiles.md) for algorithm
## Key
01001110 01010101
### Keyphrase:
"SU" (Southbridge University)
## Encrypting and decrypting:
See [decrypt.py](./decrypt.py)
## Breaking:
The last byte of the seed can be recovered by XORing the first byte of ciphertext with the known first letter as this would reveal the result of low(state_0).
From there there is only one byte of seed which can be brute forced (256 possibilities) to recover the initial seed.
See [break.py](./break.py)