# Mission 6
## Cipher used
96 bit RSA, see [casefiles.md](./casefiles.md) for details
## Key
RSA:
RSA_P = 243364925410843
RSA_Q = 233435752895819
RSA_N = 56810074591714968775551965417
RSA_D = 20668059393781354534948390157
RSA_E = 65537

AES:
74590544280538d9a171d06a807c7748
### Keyphrase:
N/A, random generated
## Encrypting and decrypting:
See [decrypt.py](./decrypt.py)
## Breaking:
Pollard's rho to factorise N.
See [break.py](./break.py)