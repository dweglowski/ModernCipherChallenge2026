plaintext = """
Harry,
I've been following the Horizon reference from the repository records and I think we've got enough to say that Ellison's paper wasn't a one-off.
I made a list of the other cases I could find. There are probably more, but these were the ones where I could establish a connection with reasonable confidence.
1. Mara Ellison
Paper withdrawn shortly before her conference appearance. Horizon requested the withdrawal through the university. Her supplementary dataset has also disappeared.
2. Daniel Price
Price was due to collaborate with a group studying links between pseudonymous writing accounts. The collaboration was cancelled and the grant was moved to a different project. Horizon had provided part of the original funding.
3. Mehta Systems Group
A paper on identifying communication patterns from traffic timing was accepted for a conference and then withdrawn before publication. The replacement project has Horizon funding and specifically excludes the dataset used in the original work.
4. Northstar Analytics
Small company working on privacy-preserving identity systems. Horizon acquired them shortly after they demonstrated that apparently unrelated user accounts could be linked using behavioural data. Most of the development team were offered positions in other Horizon-funded projects.
5. The Atlas Dataset
A large cross-platform dataset was made unavailable just before three research groups were due to combine their results. The official reason was an unresolved licensing issue. The university's correspondence mentions Horizon several times.
Individually none of this proves much. There are perfectly respectable reasons for withdrawing a paper, changing a grant or buying a company.
The problem is what happens when you put them together.
Every case seems to involve research which was harmless on its own but became much more interesting when combined with something from another field.
I've also found one particularly strange example. Horizon paid for a study which produced a useful result, then appears to have arranged for the follow-up work to be stopped. If they are trying to build the technology themselves, I can't see why they would do that.
I think we need to stop asking what Horizon has taken and start asking what they don't want anyone else to put together.
I've attached the most interesting technical report I found. It uses some terminology I don't recognise, but there are references to "linkage confidence" and "cross-domain identity inference".
That sounds rather more worrying than anonymous datasets.
Jodie
"""
plaintext = plaintext.strip("\n")

ciphertext = """
bace0d4d725afb26a5c7cc378c2fbb71b7a1e738f9bf78dc46bdc6cb498602801a358c61590a60a512673e29bb712dbab7a17ff7d335357dcc3711f90b4f10bd3a2ac1a460a55e9f1a35d33a1cedd83d88a9c6cb9bd07d469b0647cb5ef297c5d3cb9c1d18aaea5c357a3a2a7a64044fc6cb8c8f3c3ee9212ec72a489ac1b99bf256dcc3a57750a9f191e9b61cedcd271936f5e7566e91e9be74e7e4c0bd1cedd9a123793c3ea4e4c6cb4986cd27357d3e296d09882b066b88a96d096a480187b7a166eb7497abed498611f91ced11f9b5527ff7446624a5e604863911f93d2966093c3e357d066bcc37fb2d11f9c6cb4986cd271936b99b73c23e29cc37be7462f4e375b359066bd84a24a52379357af21662f41a8d5e9f6db3590a9b062344357a11f9882b590a52b5307b6d09590a3a80c0bd2a4df67241c0ded15bfa1a410935c91c2379590aca2870ed3e299b062344a6411a41a8857a640dcf32c224b9d01812671a35cc374986a57762f4f9c43e29bb712dba1ced0caafe841a412a4df67202801a358c61590a60a5f8a02dbc2668be0cc6cb49869b062344a6411a4150a931a0357d7ff7ea5c357a357dcc373b6e80c43e2910bd2544ded17192a577ad170caa307b0445efc3f115e604f0dbd84a91d23c3e8c8fb99bad062a4822bb237970eddcc3f115be0c91e9af1474f427058a5731a070fd261f326370fd261fcc3750a9b99b0563cc373a2a6d09e738d5a09f9d1a41bab09b062344357af2168e756a48f0a72668fc22dbeb46bdd9a166ebab1cd0184ce4fb2dbb71b55291d2fc22590a4ce76a48b99b5760234466ebfb4e3a5c62f43b6efb44ded1fe22cc3762f4c91c52b51a35e2d1b4e8d14a50a9b99b32e92a4d3e44307bb3592705b359357dcc378e7527053c3e50a9b99b86395ef2b3593a2a1ced22bbd77fb62d11f9efc3b5527ff79ffc92bcded15549da34fc2bd14a8c8fb359d53401282d03be0cb552f1153c3ea4e4c6cb4986cd27da343bc512d731a00061d83d66eb3eb9731dded171758cf0f21636e12668b766b99bd0cc6a48044367cdf256dcc3a577590a830fc0bdefc3d77fdbeb46bd6d09474716bffda332e96db3590ab552e2d1bab0ea57b99bd7204747c6cb1a41566e261fc6cbaa4966ebfb4e50a9b99b3a5c2dba83b1be0cb7a11a351ced6d09590ab62d11f92a4dcc372705b359357dbb719b062344a6411a41a885d01812671a35cc37ab3524a5261fe2d1b4e8dccdabed498660a588c3d5a02dba0445efc3b5527ff79ffc92bc8331882b02801a358c61590ab7a13b6e3e1e46bd1cedd83d7a64dcc361223a8032e9c91ce604db27b8f4fc22066bc6cb498622bbe2d1882b4ce426da91d2b35966ebc6cb4986cd27da343bc512d731a08095c76391e97c5557f91a35357d2668f115ded812d724b96db3d77b1de7e7e4c91c6d094747f256309a9b061a35adfc46bdcd27d14ad53480c43a5c5825d534066b3e290d5b46bd830fc0bdefc32344e604218f2668b766c64202801a358c61590a1ced8ca18ab511f9b359357db7667a640dcf32c224b91ced8b823e29c6cb4986e604c0bd863905f4e78fe2d1be0cc6cb8c8f3c3e70edf25611f9efc324b926da70193e44e2d1be0c26da91d2a5773a5c62f43b6efb446d096a480187d018cc372ec77d46be0c26da10bd46bdd018ee70d016b4e84227ad0622bbe2d16ab14cac993c3c3ea4e4c6cb498622bbdb623e4498600445efc3c6cbfe84d335fb2d11f9cd27566e3e29be0cb552993c2344b4e805f4830fd14ad3cb4986a5775549da34fc2bddb30061d83dbe0cb5527ff79ffc92bcc642eedbded1fe22cc372289d5a0b99bb3b1d84a91d2fdaf67cdd5a05b60cc379977993cc32fd9b0e2d144dbeb3022bbe2d1882b4ce49b06882b8a63d976cc373b6ed016a280d5a024a5cc37e4f92668d01812671a35cc37357d11f9cc3711f991d2f11545a097c57ff7f47ab99bfb2d11f922bb2dbcc6cb983362f4bbc466ebcc37357d7028a57711f9ad1789b1c642abed4986cd27566e261f749131a011f9882b590a9b06882b1cedd14a3b6e11f92a483bdebe0cd9a1261fbb7110bd46bd830f62e42dbcded1fe22cc373b6e80c43e2910bd2544add56d091a3511f97ac5590ac0bd2a4dcc370445efc3b4e805f402801a358c61590a7a64db623e29ad06c6cbaa49066b91e9d7cd3e1e0d5b0563ad0624b91621590acc37a4e4c6cb9bd0b99bd5340128066b8a63bea24181abed498611f91ced11f9b5523e29b62d92bc24b960a5066bdcc392bc52b5307b60a5fe842a4805f4b7a11a359b062344a6411a4178dc46bd1cedb55270ed3e293d2945a027053bc546bd1ced97c51a41efc3cd27a5776609dbeb46bd1ced6d094747f256309a91e9fe22cc37d534d3e7307bd33523799b068c8f3c3e8c8f0caabb71b99b73c2bb716d646a48b5522779c6cb4986d3353a2a8119357d3e2991e9850d3e29e60432e991d27a6481d6d51fc6cb983366eb317f3bdecc3711f991d2f11545a09b069bd045a09b06882b8331f115ffa0066bb99b590a830ffb44cd27a885d0182779d0185e9f9937cc3716bf45a08a631a35cc3766ebbab011f9266866ebfb4e73c2bb716d0947477f531936b35978dc357d7a6447474ce49bd046bdb7a17ff7d3352705d3cb4986a5773a803e447497fb26a5c7cc37ad062a48b7a16a48d83dcd271936b552f1156db32f30d5a05f82e60426681a4146bdcc37db279937d9b0f67202801a358c61590ab552a280b35944dba577f2162668fc22e60473c2261f357ad534bd77bea2be0c1ced26da91d2006131a011f9ad1789b13d29357dbb711ced0caafe84573fc6cb98338c8f5ef21ced0d4d27058119b35944dba577357dcc3744dbc91cf519d2caf0a78095c763c6cb98338c2f7a643a2a0caabe0cded1febfc6cb4986e604f115cc37e78fdbeb46bdc6cb983366091974b359357dcc37bab045a018aaf9bfc791c6cb4986d51f3e445ef2477088a96d092705e9b67a6481d69b0602bbc6cb4986e6048095e375b359c22cc6cb8c8f545afb26c6cb9bd07d469b06cc371936be0cc6cb9833266898601ced41c166ebfb4e73c2e2d102801a358c61590a8331882bc6cb1e8abb711cedd83d7a64d84a32c21ced41c166ebfb4e73c2e2d1c6cb4986e604c22c9ac13c3e50a9efc31ced309a590acc373e4491d2c6cb9833ab353c3e3a2a8119357d3e2991e9d1c25ef21ced9f263a5c4986b359357dcc3786392668830fefc33e29066b6db346bdc6cb5e9ff4f9261fad0660a588c31a353c3ebe7444db3b6e749788a93c3e1c73066b7a644747cc37bab0eb3066ebe7381c3ae604be74c22c9ac13c3e11f962f49e7b2379b8ced0182779c6cb498611f91ced11f960a512673e29bb712dbab99b3a2a1ca52ec77d468011cc3762f4f9c42d03bb712dba4e712705b359d2777ff762e4bf1f4747a280d14a2d03bb716db32544830ff9c43e29bb712dba2b99cd8a8c8f3c3e2a483b6ed33a60a5e2d14986a577863911f99b061a35c1a466ebfb4e357d27051ced18aa309a86391c7322bbe2d1882b4ce4c642c6dcbd778a573014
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



SBOX = [
    0x0, 0xE, 0x4, 0xD,
    0x7, 0x1, 0xA, 0xF,
    0xC, 0x3, 0x9, 0x8,
    0x5, 0x2, 0xB, 0x6,
]
INV_SBOX = [0] * 16
for i, v in enumerate(SBOX):
    INV_SBOX[v] = i

MOD_POLY = 0b10011

def gf_mul(a, b):
    """Multiply two nibbles in GF(2^4) modulo x^4 + x + 1."""
    # Ensure a and b are 4-bit values
    a &= 0xF
    b &= 0xF
    result = 0

    for _ in range(4):
        # If the least significant bit of b is 1, add a to the result
        if b & 1:
            result ^= a # Adding in GF(2^n) is XOR

        # Shift a left by 1 (multiply by x)
        carry = a & 0x8 # if 4th bit is set, shifting left will cause a x^4 term which needs to recduced later
        a = (a << 1) & 0xF # multiplies by x and keeps it as a 4-bit value


        # Reduce modulo the polynomial if shifting a cause an x^4 term
        if carry:
            # x^4 + x + 1 = 0 so x^4 = x + 1
            a ^= (MOD_POLY & 0xF) # subract the lower 4 bits of the polynomial 0011 (done by xoring with 0011)

        b >>= 1 # Shift b right by 1 (divide by x)

    return result & 0xF

def rotl16(x, r):
    """
    Rotate a 16-bit integer x to the left by r bits.
    """
    x &= 0xFFFF
    r %= 16
    return ((x << r) & 0xFFFF) | (x >> (16 - r))


def state_from_block(block16):
    """
    Convert a 16-bit block into a 2x2 nibble state.

    Layout:
        [ n0 n2 ]
        [ n1 n3 ]

    where block = n0 || n1 || n2 || n3 (4 bits each).
    """

    block16 &= 0xFFFF # Take only the lower 16 bits
    n0 = (block16 >> 12) & 0xF # Take first 4 bits
    n1 = (block16 >> 8) & 0xF # Take next 4 bits
    n2 = (block16 >> 4) & 0xF # Take next 4 bits
    n3 = block16 & 0xF # Take last 4 bits
    return [[n0, n2], [n1, n3]]


def block_from_state(state):
    """
    Convert a 2x2 nibble state back into a 16-bit block.
    """
    return (
        ((state[0][0] & 0xF) << 12)
        | ((state[1][0] & 0xF) << 8)
        | ((state[0][1] & 0xF) << 4)
        | (state[1][1] & 0xF)
    )

def add_round_key(state, rk):
    """
    Add the round key to the state (XORs it).
    """
    key_state = state_from_block(rk)
    return [
        [state[r][c] ^ key_state[r][c] for c in range(2)]
        for r in range(2)
    ]

def sub_bytes(state):
    """
    Substitute each nibble in the state using the S-box.
    """
    return [[SBOX[x] for x in row] for row in state]


def inv_sub_bytes(state):
    """
    Invert the substitution using the inverse S-box.
    """
    return [[INV_SBOX[x] for x in row] for row in state]


def shift_rows(state):
    """
    Shift the rows of the state to the left.
    Row 0 is unchanged, row 1 is rotated left by 1.
    """
    return [
        state[0][:],
        state[1][1:] + state[1][:1],
    ]

def inv_shift_rows(state):
    """
    Inverse shift rows operation.
    Row 0 is unchanged, row 1 is rotated right by 1.
    """
    return [
        state[0][:],
        state[1][-1:] + state[1][:-1],
    ]


def mix_columns(state):
    """
    Column mixing over GF(2^4) using:
        [1 4]
        [4 1]
    """
    out = [[0, 0], [0, 0]]

    # Multiply each column by the mixing matrix
    for c in range(2):
        a0 = state[0][c]
        a1 = state[1][c]
        out[0][c] = a0 ^ gf_mul(4, a1)
        out[1][c] = gf_mul(4, a0) ^ a1
    return out


def inv_mix_columns(state):
    """
    Inverse of the above matrix:
        [9 2]
        [2 9]
    """
    out = [[0, 0], [0, 0]]
    for c in range(2):
        a0 = state[0][c]
        a1 = state[1][c]
        out[0][c] = gf_mul(9, a0) ^ gf_mul(2, a1)
        out[1][c] = gf_mul(2, a0) ^ gf_mul(9, a1)
    return out



def rotl24(x, r):
    """
    Rotate a 24-bit integer x to the left by r bits.
    """
    x &= 0xFFFFFF
    r %= 24
    return ((x << r) & 0xFFFFFF) | (x >> (24 - r))


def expand_key(master_key):
    """
    Simple key expansion for Mini AES. Takes a 3-byte master key and produces 5 round keys (16 bits each).
    The round keys are derived from rotated views of the 24-bit master key.
    24-bit master key: [k0 k1 k2] (3 bytes)
    Round keys:
    rk0 = (master_key rotated left by 0 bits) >> 8
    rk1 = (master_key rotated left by 5 bits) >> 8
    rk2 = (master_key rotated left by 10 bits) >> 8
    rk3 = (master_key rotated left by 15 bits) >> 8
    rk4 = (master_key rotated left by 20 bits) >> 8
    """
    if len(master_key) != 3:
        raise ValueError("master_key must be exactly 3 bytes")

    k = int.from_bytes(master_key, "big")  # 24-bit integer

    # Derive 5 round keys (16-bit each) from rotated 24-bit views
    rk0 = (rotl24(k, 0)  >> 8) & 0xFFFF
    rk1 = (rotl24(k, 5)  >> 8) & 0xFFFF
    rk2 = (rotl24(k, 10) >> 8) & 0xFFFF
    rk3 = (rotl24(k, 15) >> 8) & 0xFFFF
    rk4 = (rotl24(k, 20) >> 8) & 0xFFFF

    return [rk0, rk1, rk2, rk3, rk4]


def encrypt_block(block, round_keys):
    if len(block) != 2:
        raise ValueError("block must be exactly 2 bytes")

    b = int.from_bytes(block, "big")
    s = state_from_block(b)

    # Initial round of key addition
    s = add_round_key(s, round_keys[0])

    # Three full rounds
    for r in range(1, 4):
        s = sub_bytes(s)
        s = shift_rows(s)
        s = mix_columns(s)
        s = add_round_key(s, round_keys[r])

    # Final round
    s = sub_bytes(s)
    s = shift_rows(s)
    s = add_round_key(s, round_keys[4])

    out = block_from_state(s)
    return out.to_bytes(2, "big")


def decrypt_block(block, round_keys):
    if len(block) != 2:
        raise ValueError("block must be exactly 2 bytes")

    b = int.from_bytes(block, "big")
    s = state_from_block(b)

    # Reverse final round
    s = add_round_key(s, round_keys[4])
    s = inv_shift_rows(s)
    s = inv_sub_bytes(s)

    # Reverse rounds 3 -> 1
    for r in range(3, 0, -1):
        s = add_round_key(s, round_keys[r])
        s = inv_mix_columns(s)
        s = inv_shift_rows(s)
        s = inv_sub_bytes(s)

    # Reverse initial round
    s = add_round_key(s, round_keys[0])

    out = block_from_state(s)
    return out.to_bytes(2, "big")


def encrypt_bytes(data, round_keys):
    """
    PKCS#7-style padding for 2-byte blocks.
    """
    pad_len = 2 - (len(data) % 2)
    if pad_len == 0:
        pad_len = 2
    data = data + bytes([pad_len]) * pad_len

    out = bytearray()
    for i in range(0, len(data), 2):
        out += encrypt_block(data[i:i + 2], round_keys)
    return bytes(out)


def decrypt_bytes(data, round_keys):
    if len(data) % 2 != 0:
        raise ValueError("ciphertext length must be a multiple of 2 bytes")

    out = bytearray()
    for i in range(0, len(data), 2):
        out += decrypt_block(data[i:i + 2], round_keys)

    if not out:
        return bytes(out)

    pad_len = out[-1]
    if pad_len not in (1, 2):
        raise ValueError("bad padding")
    if out[-pad_len:] != bytes([pad_len]) * pad_len:
        raise ValueError("bad padding")
    return bytes(out[:-pad_len])


def encrypt_mini_AES(plaintext_bytes, key):

    round_keys = expand_key(key)
    return encrypt_bytes(plaintext_bytes, round_keys)


def decrypt_mini_AES(ciphertext_bytes, key):
    round_keys = expand_key(key)
    return decrypt_bytes(ciphertext_bytes, round_keys)







def generate_key(key_phrase):
    key = encode_ASCII(key_phrase)
    # negate each bit to make it less obvious
    key = bytes([~b & 0xFF for b in key])
    return key


key_phrase = "KEY"
key = generate_key(key_phrase)
print("Key:", " ".join(f"{byte:08b}" for byte in key))

print("\n\n")



plaintext_bytes = encode_ASCII(plaintext)
encrypted_bytes = (encrypt_mini_AES(plaintext_bytes, key))
print(encode_hex(encrypted_bytes))

print()

ciphertext_bytes = decode_hex(ciphertext)
decrypted_bytes = decrypt_mini_AES(ciphertext_bytes, key)
print(decode_ASCII(decrypted_bytes))