# Mission 5
## Cipher used
Mini AES, see [casefiles.md](./casefiles.md) for details
## Key
10110100 10111010 10100110
### Keyphrase:
"KEY" then negated
## Encrypting and decrypting:
See [decrypt.py](./decrypt.py)
## Breaking:
Once mini RSA is implemented, a simple brute force over the 24 bit keyspace is possible.
The biggest optimisation is decrypting only a few bytes from the start and checking if they are printable characters and stopping early if not (saves a full decrypt for many potential keys).
See [break.py](./break.py)