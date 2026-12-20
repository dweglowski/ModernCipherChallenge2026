from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

import math

import os

plaintext = """
Technical Assessment - Cross-Domain Identity Inference
The purpose of this test was to determine whether apparently unrelated behavioural signals could be combined to improve identification of an anonymous user.
The test subject was given four accounts on unrelated services and instructed to keep them separate. No real name, common username or shared profile information was used, and the subject was told not to reuse any distinctive phrases.
The analysis was carried out in stages.
Language model
The writing samples from each account were compared. The results were better than random guessing, but not sufficiently reliable to establish that the accounts belonged to the same person.
Interaction model
Typing rhythm, response times and patterns of interaction with the interface were measured. Again, the result was suggestive but not conclusive.
Network model
We then compared the structure of the subject's interactions with other accounts. This produced a useful signal, although it was affected by changes in the subject's routine.
Traffic model
Finally, timing information from encrypted connections was examined without attempting to recover the contents of the communications. This produced another weak but measurable signal.
None of these methods is particularly impressive in isolation.
The interesting result came when they were combined.
The four accounts could be linked with a confidence far beyond that obtained from any individual test. Removing any one of the four models reduced the confidence, but did not destroy the linkage.
We repeated the experiment after deliberately changing the subject's behaviour on one account and replacing several of the accounts entirely.
The result was broadly unchanged.
This is important because it suggests that we are not identifying a particular account. We are identifying the person represented by the collection of accounts.
There is no requirement to break encryption, recover the contents of private messages or discover an identifying piece of metadata. The signal is distributed across apparently unrelated observations.
The obvious weakness is scale. This test used a known subject and a relatively small amount of data. There is no guarantee that the same effect will survive with a much larger population or less complete information.
Even so, the result is difficult to explain as an artefact.
One conclusion seems unavoidable: The separation between identities is much weaker than the separation between the datasets suggests.
A second result may be more significant. The models used in this test were developed independently by researchers working in different fields. We did not design them as parts of a single identification system.
This raises the possibility that other apparently unrelated signals could produce further improvements.
That question has not yet been investigated.
Assessment: preliminary evidence for high-confidence cross-domain identity linkage.
Further work recommended.
"""
plaintext = plaintext.strip("\n")

ciphertext = """
-----BEGIN RSA PUBLIC KEY-----
Modulus (n) [Hex]: b790313a91ee8d74286158e9
Public Exponent (e) [Decimal]: 65537
-----END RSA PUBLIC KEY-----

-----BEGIN ENCRYPTED AES KEY (RSA-CIPHERTEXT)-----
7c644d2c6c0332d3d84d307e6ee40aa977b5c1a473068aca
-----END ENCRYPTED AES KEY (RSA-CIPHERTEXT)-----

-----BEGIN ENCRYPTED MESSAGE (AES-CIPHERTEXT)-----
09b5da31bea63337487117caa603acb939e1f8b561eab431d3ce54b199f2596f9343d35de02306e863a1456dec608998f4992f9aaf459f987df532cd3d7834a05d22d90e0ad8ae6e5a8ccdf5866af6db2ac82e2c82e7727ffc4354a529661d938f15f5fe2d69cff76113fa834ee24a7289dde8bafe62dc15a75e0b798fcd76f32cde47c7c7dc8ab52c3dd5bcb881358c2a75f64b8917e0da3ab7675ef4ef3852b96064f3d6d8816aa20612fcb2d6a451e5e688d51add6c80959652ceaf0de9b1ec82847f02ec5dee17734e754885054b182e6e3dae8c455fb370b3b0a55735b9726a2a9b8ea1bd5791e210837a5e186894e8b21a4fe56aba31d538eab449bef943a7da98a5fa89478d7fbc09315975ffa4e90cd95315342e075c2f3076070c97dd024a74678f75aceda8326cc4d00f4b6164569678eea9abc3fcf47aac8bd1094e298d6fd4d3e094010f05cf41f9dab92d7a3b6c76351aa420136396c190464c150d4190521dabf35c65a0bb439b763c01f4b75535503d091b2781cc3c07414de208fea018f1b1831e1989313a271bfa898f34645bc8e6e0ebd2fee1055b1d9627aada16f451628c045ce746aa058fb1862f26469627fd6bb00174232d732a6241de438686f0bfc08817b69f11200f3d3f8fdb10fffeed6f8066c0a1ba751d3deb6a6c3ef575c06746ae2f6e5f890f250f76971552f5013a538c643085a79370cf3f06d57f267961509bf601ef61bb66a3ed8319ef51ad1d64ed7fe2d816316f1931b2f55348871c38e370c5475feb54dfa2a7941f22970c4efed0bd41fd2582cc1ad3bba5c17e025b1126c7c9fa76a5d913af1e5f38e36104ee93deeae0d9f16a032ab3fe6c730ee9b8bb533db40b761c4482a6672499435e3e1b67ef8bc36f53050a12ddf26ab2ca6b483da08493397d4a9d17bf6a4386c9a71b034b2a7c8da0ab5e457b440ffe2866db684040c2f4fcfa8a83b7f5db641524acaacd397b56f23b602e9ad7cc7eb7fd050483d4b6385fe3dedbf5b00eb8c0fd749d63bb82ae0977d898840b23487654902abd1c413d567ac88de58213fe5ef30fbb64c13960f1c26d5bc2c476d7dc82b1a1d1216efaacd80803f051fa13e1f3b3c6c37cd97437ed8ae224ecf121ff81f61b727f24bdef7591c04c5f0e2b78fef7e842789af8d099777c4c0f347ec67d2b06ebe9f7e3772d36f060420be2538a203e6ea522f226af2f18e921afa57f3794f55ea046a5f6896ded0383f73a1df9a674b71c2073d39c055d07edd31edddcdf761c371ac2855eedc135450f1575ee65a0197341ea1ee4e39c621326845a2a7e6f21ec1172167ba6cda38ddffbeeef60b28bc734451e5ae6a01da02e5124d702e3b717ec0254861522b333a07971bb18fffdfd6a47386a49fe490956c9f8b356cc61a9f5fb680863bb4b13f8b9f225f14a75e4a2b09a7713dfc3fc3d47d4d7a1d472e03ca57e194b6af17c14c66430153507e5273500bf4a7ee765a6f49e55e03c05069539e3b592ef540ddca90306b132e6cd41c1d7943715755db2821c3eff292d047ff6db0ed8df4c936db5947698ac7a81931505553b95bbce977351944ffd22c7d99af173c78d4f5d51e24413170874b91bcc1cebbd0783bb5168970c52bd04b47b8bd146da0d14a27ff5e43ff66fbc66acbd5de73070969e7a6bf1220ced611cf2e21194a6a71279563ce64f8664d4394dfb08ddff0dd50598b39da02cdd33390d2ffb19fb3f3ccc17cfca68f2b1420900b78389bd2ed8a8c3ad1128da52990b72e7bef04ea2ab99a586fa2f1d7af83336b24b70d6ef460b191f30355f70bfbd2681acb46e7a886d5fb3b1491fd261a556042c4a0854911b71ed820e133e99cb3c6b01d9bf97ad6d6af25cc277aec30b0e648d5c24e052bea7401680be9d0683bd6bf7008ba602dd84b82691f996737feb3599e2a0bb5e2348a92dfa8f299c5cb375f194dc590d061efd3a89739b0849b35d511947fc590cd0c7ff7cc14c57c787e8cc224c74e0e004e736655c1a9603cc4b63e3803ae92775e4db3b300f1b784ca797e03feef3dd553b199f490951dfd020890358b3281c605d7ad23152621bf3ac9b3e025b936e6df5ec5f2c6bfa80fd171ebd369129b5a13c6306b499f1058e2cdb1c037e4c7cb9a0a000762ac3c6dcb84e3c76a57364dd10ba51a92c21f647b8cf96805e330077f9d1016dd2c2e7a50483f7b0201c5f894ec63b5e295b6620a9c434b35fb9fe4fb38e2e187e8070918f1371097700fd716676632d76793ee90796a8f384ebfc67e1bbc2a14c278c9722ccc63dfdb58e54842803937e27af9ac19598b89245d2f5dcdc8f2df43812fc54dbb39112bf2b7275ff3b4998f20990c6233e58f2aa8787a18c5fa8a72f6d92912b42aa8dedfbc941f952b9c96733b1c951c382f603a8a9542ec9fb4a7789a166e8e880f715985d0262e4f6481efb535a0edf257a284d71ffbcd71b6b0cc4e545ea4b9d9566f61824c0b670658c1c899f560930429d5e5c34f0cba5e59a4525d8404e5c0ceab260ce9144a3ea8e2e26d3fb7e1dfeccdf1c068c1fbdd8db5816ede9dd6f5500383800f60c6b75939895cff2938c036ff40c09e4f7c7b187e332ec9773661de22a585ae508a6a7f604b40d4d3852e1b0bdce04d4be03907335c720f075920fa7b59a3e973a3de9302857fd722f392c3eca3ce601a25d55ecfa8d4d07e11e1770f6e87778388913d7455e40796a3a73fdeabe1a3161cff8f629b27b4e50d2350dd44e84c81f8bfe1f40f8e1f8dde1b185129acc2aee9fb3fe2a74fb49a5eb8b925df345c24e9923d5a2667cfb804b0e4d93713889e150e50ec42bb62709bf5f5e43e69c9f55a897e044cb5d9c50fe949232c865ee9f63ea432c95435491959e76d7a2a5748215c86accf7055caa82965fd44019dc315b858bfbf03e0edfd7cbb6162ae2598de72cf9d82dfa3a80ac6c259614e24fce8151b15735942bd63f94f3eca296239a10b83a36aa39a423c62f7731ce4553577332c88fd646910471d8442f8b38c6ffc7c0502bd40df84166d410ca26c050f9e93481ce96b246bc7424947584d88b31fd4e486a07bee75a26704d337ffde3d4c76a46ad7b9d7fc523724afaad45e088beb118c6d0492abfef9cc1ac2487cd57891202b3ffc28170d2fad7e3c6afc5937bc00b4e32655bc5817cf2daeeb28b6998259bc5ff87819e9ca24fdecba484dbda5968e740338040c822c8a07d8f24a4da1dd8bd299cddb1ccf27ff78a95c588a308ec4bbf60f077f7988cce64b80e9e59b8ecb518ad573af47e0651dd48032abaf417d8358e5fcde86783a15f4c15028328de3cdaa41b0ea5ebf51e02eb59a2416a3f74c5ac15e9cb27ab3b2f94db3d1034129167f0ab4dedee867d681745e03b2138ba80622f5cb89c6feb6a1ca2097c4be27b81ae677979a528f7eb01b2a44b191728e4498450c9e6308b191e54264819219183918965afecab4c87f2ced07ef3132aef2e0c1eb7e805eaad69d81558675203cd2ec0490d0178458fa09ce50dcbc28947975f16977fdfd07bc39c16c0b4ab3df4a53b20571040f58ebcabd5a4515f5a1c40f35580495a643e9cf084bda42ec7d1b9d263d64b66f2687d1bf1166ad54411a70755522198d6a4026deb6c9b1781902240ed0543b905fce4fee1a10f374d889614b1abf62e1aceb987a2c691e2224a0018ef84dcd8832bd510b2b67b706ec6752ef3ebc9ce6a1015bc086c78feab016147729da2997c0b86b4c3989438b09209035fdca6d5c045b830612dd2beb23e434d002105b7c01800a10ec3f40bd27732a88036b5073ce2a033bba21e726334641ab9fad0c213763f3b7ba85f7bfd5adeaf2231c648beb77538b0b8509f361669804370939270d6b75e12a7515cff35d7c8bc64c61279e91cdf76cadd11a804f9c4b9cd535f72aa0ca5e6e71865b228de6a59715456ebd6a3f61247236221f0d4f4b3ba2ebb64419ec0797b336ff64f53d3f5c86d7324a873765dfe20dd03d16ae0e3c0911f82c39da1ebc139233a4787d90e8a3425058dd22b65a3de4fcdaf20ebbcc92159fe3c769ed42c402df8b307b0fac426b143d76144e9af93430fe0479dd82e1dd5aa022fb4dbeecd3d0a586733079ec100d06f471a76a524a598e85f51f269536603b7c003bccf76a6e897829f2e14c7e1640b2bc8cca8aad07377edeb66dcda305202825c54004374337351
-----END ENCRYPTED MESSAGE (AES-CIPHERTEXT)-----
"""
ciphertext = ciphertext.strip("\n")






"""
The message is encrypted with AES-128 CBC and the key has been wrapped with a mini RSA cipher.
You are allowed to use existing libraries or cyberchef for the AES-128 once you know the key, but not for the RSA or factorisation, that you must do yourself.
IV is prepended to the ciphertext.
The AES key is wrapped in a mini RSA cipher as 2 blocks of 8 bytes each (zero padded before encryption).
"""

def encrypt_AES(plaintext, key, iv=None):
    """Encrypts the plaintext with AES-128 CBC using the provided key."""
    plaintext_bytes = plaintext.encode('ascii')

    if iv is None:
        iv = os.urandom(16)  # Generate a random initialization vector

    padder = padding.PKCS7(algorithms.AES.block_size).padder()
    padded_plaintext = padder.update(plaintext_bytes) + padder.finalize()

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()

    # return ciphertext
    return iv + ciphertext  # Prepend IV to ciphertext for decryption

def decrypt_AES(ciphertext, key):
    """Decrypts the ciphertext with AES-128 CBC using the provided key."""
    iv = ciphertext[:16]  # Extract the IV from the beginning of the ciphertext
    actual_ciphertext = ciphertext[16:]  # The rest is the actual ciphertext

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(actual_ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(algorithms.AES.block_size).unpadder()
    plaintext_bytes = unpadder.update(padded_plaintext) + unpadder.finalize()

    return plaintext_bytes.decode('ascii')  # Convert bytes back to string


def is_probable_prime(n, rounds=40):
    """
    Return True if `n` is probably prime using the Miller-Rabin primality test.

    The probability of a composite number passing all rounds decreases
    exponentially as `rounds` increases.
    """

    # Trivial cases
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    # Factor n - 1 into:
    #     n - 1 = d * 2^r
    # where d is odd.
    d = n - 1
    r = 0

    while d % 2 == 0:
        d //= 2
        r += 1

     # Perform the Miller-Rabin witness test multiple times.
    for _ in range(rounds):
        # Choose a random witness in the range [2, n - 2].
        witness = os.urandom(1)[0] % (n - 4) + 2

        x = pow(witness, d, n)

        # This witness is inconclusive.
        if x in (1, n - 1):
            continue

        # Square repeatedly, looking for n - 1.

        probable_for_this_witness = False
        for _ in range(r - 1):
            x = pow(x, 2, n)

            if x == n - 1:
                probable_for_this_witness = True
                break # probable prime for this witness

        if not probable_for_this_witness:
            # None of the squarings produced n - 1,
            # so n is definitely composite.
            return False
        
    return True





def generate_prime(bits):
    """Generates a prime number of the specified bit length."""

    high_bit_mask = 1 << bits - 1 # Used to set the highest bit to 1
    low_bit_mask = 1 # Used to set the lowest bit to 1
    
    while True:
        # Generate a random number of the specified bit length
        num = int.from_bytes(os.urandom(bits // 8), 'big')
        # Ensure the number is odd and has the correct bit length
        num |= high_bit_mask # Set the highest bit to 1 so it is definite the correct bit length
        num |= low_bit_mask # Set the lowest bit to 1 so it is odd
        if is_probable_prime(num):
            return num



def generate_RSA_keypair(key_size):
    E = 65537  # Common choice for public exponent

    size_p = key_size // 2
    size_q = key_size - size_p

    found_valid_pq = False
    while not found_valid_pq:
        p = generate_prime(size_p)
        q = generate_prime(size_q)

        if p == q:
            continue  # Ensure p and q are distinct

        n = p * q

        # Make sure modulus is key_size bits long
        if n.bit_length() != key_size:
            continue # skip if not

        phi = (p - 1) * (q - 1)

        if math.gcd(E, phi) != 1:
            # Not coprime, try again
            continue

        d = pow(E, -1, phi)  # Modular inverse of E mod phi

        return p, q, n, d, E


def print_RSA_public_key(n, e):
    """Creates a printable representation of the RSA public key in a readable format."""
    result = ""
    result += "-----BEGIN RSA PUBLIC KEY-----\n"
    n_hex = n.to_bytes((n.bit_length() + 7) // 8, 'big').hex()
    result += f"Modulus (n) [Hex]: {n_hex}\n"
    result += f"Public Exponent (e) [Decimal]: {e}\n"
    result += "-----END RSA PUBLIC KEY-----\n"
    return result


def encrypt_chunk_RSA(data_chunk, n, e):
    """Encrypts a chunk of data using RSA encryption with the provided public key (n, e)."""
    # Convert the data chunk to an integer
    m = int.from_bytes(data_chunk, 'big')
    
    # Ensure m is less than n
    if m >= n:
        raise ValueError("Data chunk is too large for the RSA modulus.")
    
    # Perform RSA encryption: c = m^e mod n
    c = pow(m, e, n)
    
    # Convert the ciphertext integer back to bytes
    ciphertext_chunk = c.to_bytes((n.bit_length() + 7) // 8, 'big')
    
    return ciphertext_chunk


def encrypt_AES_key_with_RSA(aes_key, n, e):
    """Encrypts the AES key using RSA encryption with the provided public key (n, e)."""
    # Ensure the AES key is 16 bytes (128 bits)
    if len(aes_key) != 16:
        raise ValueError("AES key must be 16 bytes long.")
    
    encrypted_aes_key = b""
    
    # Split the AES key into two 8-byte chunks
    CHUNK_SIZE = 8
    for i in range(0, len(aes_key), CHUNK_SIZE):
        chunk = aes_key[i:i + CHUNK_SIZE]
        encrypted_chunk = encrypt_chunk_RSA(chunk, n, e)
        encrypted_aes_key += encrypted_chunk

    return encrypted_aes_key

def decrypt_AES_key_with_RSA(encrypted_aes_key, d, n):
    """Decrypts the AES key using RSA decryption with the provided private key (d, n)."""
    decrypted_aes_key = b""
    
    # Split the encrypted AES key correctly sized chunks based on the RSA modulus size
    CHUNK_SIZE = (n.bit_length() + 7) // 8  # Size of the RSA modulus in bytes
    ORIGINAL_CHUNK_SIZE = 8  # Original chunk size of the AES key
    for i in range(0, len(encrypted_aes_key), CHUNK_SIZE):
        chunk = encrypted_aes_key[i:i + CHUNK_SIZE]
        decrypted_chunk = encrypt_chunk_RSA(chunk, n, d) # Decryption is just encryption with private exponent d
        decrypted_chunk = decrypted_chunk[-ORIGINAL_CHUNK_SIZE:]  # Take only the last 8 bytes (original chunk size)
        decrypted_aes_key += decrypted_chunk

    return decrypted_aes_key









def print_encrypted_AES_key(key):
    """Creates a printable representation of the encrypted AES key in a readable format."""
    result = ""
    result += "-----BEGIN ENCRYPTED AES KEY (RSA-CIPHERTEXT)-----\n"
    result += key.hex() + "\n"    
    result += "-----END ENCRYPTED AES KEY (RSA-CIPHERTEXT)-----\n"
    return result

def print_encrypted_message(ciphertext):
    """Creates a printable representation of the encrypted message in a readable format."""
    result = ""
    result += "-----BEGIN ENCRYPTED MESSAGE (AES-CIPHERTEXT)-----\n"
    result += ciphertext.hex() + "\n"    
    result += "-----END ENCRYPTED MESSAGE (AES-CIPHERTEXT)-----\n"
    return result





def generate_AES_key():
    key = os.urandom(16)  # Generate a random 128-bit key
    return key


# AES_key = generate_AES_key()
AES_key = bytes.fromhex("74590544280538d9a171d06a807c7748")

iv = bytes.fromhex("09b5da31bea63337487117caa603acb9")

# RSA_P, RSA_Q, RSA_N, RSA_D, RSA_E = generate_RSA_keypair(96)
RSA_P = 243364925410843
RSA_Q = 233435752895819
RSA_N = 56810074591714968775551965417
RSA_D = 20668059393781354534948390157
RSA_E = 65537

print("Keys:")
print("AES:", AES_key.hex())
print("RSA P:", RSA_P)
print("RSA Q:", RSA_Q)
print("RSA N:", RSA_N)
print("RSA D:", RSA_D)
print("\n\n")




encrypted = encrypt_AES(plaintext, AES_key, iv)

new_ciphertext = ""
new_ciphertext += print_RSA_public_key(RSA_N, RSA_E)

encrypted_AES_key = encrypt_AES_key_with_RSA(AES_key, RSA_N, RSA_E)

new_ciphertext += "\n"
new_ciphertext += print_encrypted_AES_key(encrypted_AES_key)
new_ciphertext += "\n"
new_ciphertext += print_encrypted_message(encrypted)


print(new_ciphertext)
print("\n\n")


AES_key_encrypted = ciphertext.split("-----BEGIN ENCRYPTED AES KEY (RSA-CIPHERTEXT)-----")[1].split("-----END ENCRYPTED AES KEY (RSA-CIPHERTEXT)-----")[0].strip()
encrypted_message = ciphertext.split("-----BEGIN ENCRYPTED MESSAGE (AES-CIPHERTEXT)-----")[1].split("-----END ENCRYPTED MESSAGE (AES-CIPHERTEXT)-----")[0].strip()

AES_key_encrypted = bytes.fromhex(AES_key_encrypted)
encrypted_message = bytes.fromhex(encrypted_message)

decrypted_AES_key = decrypt_AES_key_with_RSA(AES_key_encrypted, RSA_D, RSA_N)
print("Decrypted AES Key:", decrypted_AES_key.hex())
print()
decrypted_message = decrypt_AES(encrypted_message, decrypted_AES_key)
print(decrypted_message)