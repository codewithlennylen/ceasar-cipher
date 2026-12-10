import string


def caesar_cipher(text: str, shift: int, *, decrypt: bool = False) -> str:
    """Encrypt or decrypt text using a Caesar cipher."""
    if decrypt:
        shift = -shift

    shift %= 26
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase

    shifted_lower = lower[shift:] + lower[:shift]
    shifted_upper = upper[shift:] + upper[:shift]

    table = str.maketrans(lower + upper, shifted_lower + shifted_upper)
    return text.translate(table)


if __name__ == "__main__":
    message = "g fmnc wms bgblr rpylqjyrc gr zw fylb. rfyrq ufyr amknsrcpq ypc dmp.bmgle gr gl zw fylb gq glcddgagclr ylb rfyr'q ufw rfgq rcvr gq qm jmle. sqgle qrpgle.kyicrpylq() gq pcamkkclbcb. lmu ynnjw ml rfc spj."
    message2='https://www.pythonchallenge.com/pc/def/map.html'
    encrypted = caesar_cipher(message2, shift=2)
    decrypted = caesar_cipher(encrypted, shift=2, decrypt=True)

    print(f"Original:  {message2}")
    print(f"Encrypted: {encrypted}")  # Khoor, Zruog! 123
    print(f"Decrypted: {decrypted}")  # Hello, World! 123

