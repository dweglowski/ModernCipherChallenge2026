plaintext = """
From: Research Repository Administrator
To: Research Office, Southbridge University
Subject: Withdrawal request - Ellison, M. / Residual Structure in Anonymous Interaction Data

I am writing to confirm that we have removed the above preprint from the public repository following a request received on 14 May.

The request was not made by Dr Ellison directly. It was submitted on behalf of the university and asked that both the manuscript and associated supplementary material be withdrawn pending review of the methodology.

Please let me know if this was not authorised by the Research Office. In particular, the repository team would normally expect the author or department to initiate a withdrawal, and I cannot find a corresponding request in the original submission record.

---

From: Research Office, Southbridge University
To: Research Repository Administrator
Subject: Re: Withdrawal request - Ellison, M.

Thank you. The request was authorised, although I don't believe it came from the department.

I have checked with Professor Whitmore, who confirms that the work is currently subject to an external review. We were asked not to circulate the manuscript while that review is under way.

The external organisation involved is the Horizon Foundation. They have been supporting some related research in the faculty, and their legal team contacted the university to request that the paper not be distributed until the review is complete.

I don't have any further details on the review itself. The instruction came through the University's Research Risk Committee, so I assume the appropriate checks have been carried out.

Regards,

S. Patel

---

From: Research Repository Administrator
To: S. Patel
Subject: Re: Withdrawal request - Ellison, M.

Understood. I have updated the record accordingly.

For completeness, there is also a second request in the system concerning a paper by Daniel Price. That one has not yet been actioned because the paper is still under review by the publisher.

The wording is almost identical:
"Please ensure that materials relating to cross-domain identity attribution are not circulated while the current methodological assessment is ongoing."

The contact details are the same Horizon Foundation office.

I thought you would want to know.

Best,
A. Greene
"""
plaintext = plaintext.strip("\n")

ciphertext = """
13d820908b15fd93a2544218237271702e123bec97af02c4a8069fac756fb43cda4e3354d709a206d70f3ebcd908d6c56de02a46eccbf429997ff53f4cc813ea9b8796f91059c412c21605120f4606fb6049dd87f243a6fa6606d8a311752b26286d46eccf7e83cf958728428d77f66eed34c73e2e3327f08b843e83ed47d9fde6e575b7be3445ff584a4aa7d8c019dba02c0f85fb9b3cdbd9bbd4c573ebbdffbde2f0f7227df25b8de4047a11cb3396f5f7f495ddf1b5c3eeefbf02067e1dd718d06dae5bc0ba1ca9a2263a2cc2e4f9aacddeb7af5082282f31e76993b1995555d76eb16a66574536b4f020dcf7d05670b6ac26e9bc0f84715e46b318dfc2a4d96b1fd1fa3f72432e2f6ee9314d0529cd4be884cd18df87e4e1161fba872febc87d9f38056fbbcc4c3302cc6596d984dd63201e0325b464f08cfa7e085611e5bf423f704df6af5ad2f78564c389aa2cbec844707cdba2a9de8932dc7f99cfb2661a50f627e2b1668c2069a97e9ebc98d269e5e9ce2a974072c39ebcac586b33938f9e41d87c64f6587d743a08bf327b7e939ec14dfd199ddfba5a51e3da363cf20ae4e2641aacb6be2ce1b863b04e68d246c6f962298065f438a87b28180bedbde210e72f4eab656a3cfd472451e74aa3235a4942916c68c3585fb3d317dc178ac7a2a6bb85896410fceb056d05405bcbbf9d88d67b29f0c073fd5ea9da37715a9e1388688ab2de265adc99e7bb7311df3e9243e5dc661984f7277cfedc2e5e0cfa0b9954615b3fab052e9a0862f2cc307e9f338ce08cb7a5bc43c876fffa39c8677b2ef737fd721355ab5695219754d6cbfabb2dfb84e957ad963b2a5bac669cf0a86d530c122263a5c3e80fb383eb46c79c7a9de654e1b883b47f415d164d828cd702a5a14e16bdca9b7f4ceb987e50768a82aa2894ecfe4ce95d573b03303d5603b431894f18d94b2e784c7e8057065a2c82276fa9d14e22705e4faf499eb5ebd5033dacf93a0740aad422366de1998a312b1806582fc2837a24150d5e866c53135a86828280174b120abb00e5c406a53276908fabcb36778c8e04b3acc6c5a335354f8d957936510bd0de8b09ae40a97b65083769a15de02725b8d85a76dfd2065bd75e8b6ade75e7e0972e3dca602e946bec05e29af33669f586d5f3811ecb945151759e0131e4c911235b2b4724f77a4deb8ac90b63397d473e9e67b378ffc20d4d2a0b7370c0383f35baedc84023e6ade40a1aa07e390a05217189583e0a0731e6d7526527b8d8e46cd5b6463d1cc651fcddb0f86843ce8cfa140c054cd8e0789a3918c33723a00d1b1f6a0165ccc45b96ac1b5b21361507530def00f792d1e644aa19330aa52aac00bf97c8cd568a98b3ece84e6b0a4965709cf8ab5e576b1e24ef694f11f94a135d529284318d697da13a331695065146cb11f014856f5f9e5b246fd165d7df72f0d92ffe46adef7f869b8a93f82c018063ea33bb0c9ace72e214b3bcd5c0e5d7b2e8655ead3781b9b583394e8cc159228d8fd7342c6f01314ecba7d58287ef4b0717394689c07f378b92982f417c34e91bb18320c0d39a1644178767258d394fb48a58c67308a890a6a549ef96c33b592baf1de2bbf6a0f5c2d4ef20598c580db59de5d0b233ecee9f0ac870eebb2bccf6ff2e6cd1ee086a06995c5f570a9ce4fbfa149badfff7107d2f9605dd4443466970a141a82be7a67fb812146e9c038860450e63ec7e729bd2397a16b706b09df15646fb36f2cd405982ce1503869d469766338cce3b1a8b66aeb858a9a78033aa99d22ff0c4fcf527dc74c3cd66b002c0c406bca570e20e372c2302757edbb217c6cb56ba19d4f62dd1bceae8400600e5580677916d019141ccf1ee8eb3063562ca1c330aaba5ef7f881d2c22a976c2abae66aab94bf070cbcfad02882a432c75bce62a8226ff2cd8d1f6d8a0754a2fa99cfab15419522a0239ff96bbc760bea6f88301d7aed8e4a4c83a9b9738a957351e2216695b806e4b0b51ee73260d65d1768cf5a4157b1b829e22c6033925af9d5886241f487a216d0089584d0255c3ca84b38f98ccfce395763ccb32b4db1e46323c6223f87b55750b2723b950455131eab55d5de2aeb3e6a4d51c98f821ea555a09a1d0601859e777963b17c1b291ad995e2dd64859e67688b734ba5a10fed41e81783ba81737bd800823227dfa54c165b8957d70538623aac99a25aa9163787165b13564465868ea34130e8a24ecbe579a733de623e6b6db08ca5ffcd7914cc3d41eaeee172d5f837fa1010e88d8ba22dc551ba4cdb03ba657a5962041afab74d55209420465752e9070952e7687f184abe2c4f205945248c3234db10de7cc4eb09ed848fac3581a1e971bacc8ab3812b82698ee5a012713bf87b680f96a2971d562d6d360ceea761012e95b34a3edd7a52cc7006e37d84c04d98dcb4a8a0c4ba7f18fc537b60aad497db2d5499ccd2bbdfb6c5e7d429d837c7c141f554e82407784c8a65b1e02362cc391eae5d71b09aea6e28801a83186aa1dbda1aeeb9fa51f7f0b61fe937aff7dc95805360dcb91e708cc31fc94dd05cc64fa926c15dcc5f5d33d57fd76b01316cf349c018c2950245b20de0ec504f7a2bcf391453dc37a112f0e1d306da52bc491e4bf4b22fa995015c23b26b3b785d357fcdab5ebd84619905a3efa09240e35e546a330bb041bc406a6a16ccb0749ad015b3d6bda37dd760386b04929c85bfd1e0d1ea6e61007ae0a5f74eb8782d30b0044f44a34f84165d36545fc78bdc293c624586dc91d7d13228455d91a55ce3b12c2379e1d80e7a8022bbf96168252aea3feb89f7270e328b1ecfcc169433c657527eafdc21c6730b4721a5faae5fcf5b4f9cc5cc48ad6bf2bc7e1e4bf7238f787ac2317397b83b5920849c7bddcb44d504547be63bce8f6031366f08b7fb3bb83f9f20cde207040ebaafb97a1c01797aaa1c03a14abb717bad1d4f9735086a8a52af797f057db73b9dfac70d2f22765ccd46e58755eb77f96cf3349028bcd0a2a8c4c7222c62e5aa3f40e97f9751947a8037f3ec81ba290b7594045f073ff41b2d5ef5bb9d5efbfe6315f678002c18547a010bb0700d54cc161cdfcfa06e405cab87ac0749e93a535ef9d3115f1089aa04669bd7bd47e88ee89ad4a2d3afe7b3a5e4c45e6c00f82add413abe79e76b16c108dc40c0f246425cf75e19ae2246c4dded6764f2457aedd82825f47712009ddf65ef1ee1e76
"""

ciphertext = ciphertext.strip("\n")

def encode_ASCII(plaintext):
    # Encodes the plaintext as 8-bit ASCII
    encoded = b""
    for char in plaintext:
        char_code = ord(char) # convert character to ASCII code
        encoded += char_code.to_bytes(1, 'big')
    return encoded



def decode_ASCII(encoded):
    decoded = ""
    for byte in encoded:
        decoded += chr(byte)
    return decoded

def encode_hex(text):
    encoded = ""
    for byte in text:
        encoded += format(byte, '02x')  # Convert to 2-digit hexadecimal
    return encoded

def decode_hex(encoded):
    decoded = b""
    for i in range(0, len(encoded), 2):
        hex_pair = encoded[i:i+2]  # Get a pair of hex digits
        byte_value = int(hex_pair, 16)  # Convert hex to integer
        decoded += bytes([byte_value])  # Append the byte to the result
    return decoded


def ROTL16(value, shift):
    # Rotate a 16-bit integer value to the left by the specified number of bits
    return ((value << shift) & 0xFFFF) | (value >> (16 - shift))


"""
Encrypt:
foreach byte:
    Keystream = low(state)
    cipher_byte = plain_byte XOR Keystream
    state = ROTL16(state, 5)
    state = state XOR (cipher_byte << 8)
"""
def encrypt_stream_cipher(plaintext_bytes, key):
    # Encrypts the plaintext bytes using a stream cipher with the given key
    state = int.from_bytes(key, 'big')
    decrypted = b""
    for byte in plaintext_bytes:
        keystream = state & 0xFF  # Use the least significant byte of the state as the keystream
        cipher_byte = byte ^ keystream  # XOR the plaintext byte with the keystream byte
        decrypted += bytes([cipher_byte])  # Append the decrypted byte to the result

        state = ROTL16(state, 5)
        state ^= cipher_byte << 8

    return decrypted


def decrypt_stream_cipher(ciphertext_bytes, key):
    # Decrypts the ciphertext bytes using a stream cipher with the given key
    state = int.from_bytes(key, 'big')
    decrypted = b""
    for byte in ciphertext_bytes:
        keystream = state & 0xFF  # Use the least significant byte of the state as the keystream
        plain_byte = byte ^ keystream  # XOR the ciphertext byte with the keystream byte
        decrypted += bytes([plain_byte])  # Append the decrypted byte to the result

        state = ROTL16(state, 5)
        state ^= byte << 8

    return decrypted







def generate_key(key_phrase):
    key = encode_ASCII(key_phrase)
    return key


key_phrase = "SU"
key = generate_key(key_phrase)

print("Key:", " ".join(f"{byte:08b}" for byte in key))
print("\n\n")

plaintext_bytes = encode_ASCII(plaintext)
encrypted_bytes = (encrypt_stream_cipher(plaintext_bytes, key))
print(encode_hex(encrypted_bytes))

print()

ciphertext_bytes = decode_hex(ciphertext)
decrypted_bytes = decrypt_stream_cipher(ciphertext_bytes, key)
print(decode_ASCII(decrypted_bytes))