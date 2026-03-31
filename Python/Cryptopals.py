
# Set 1: Basics

"""
Convert hex to base64
"""

import string
from base64 import b64encode



def hex2b64(data: str) -> bytes:
    if not all (c in string.hexdigits for c in data):
        raise ValueError("Not valid hexadecimal")

    return b64encode(byte.fromhex(data))

def main():
    hexl = '49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d'
    ans = 'SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t'

    result = hex2b64(hex1)
    print(f"correct? {ans == result.decode('utf-8')}, rsult: {result}")

if __name__ == '__main__':
    main()


"""
Fixed XOR
"""

def xor(a: str, b: str) -> str:
    if len(a) != len(b):
        raise ValueError("Lengths must be equal")

    return hex(int(a,16) ^ int(b,16))[2:]

def main():
    hex1 ='1c0111001f010100061a024b53535009181c'
    hex2 = '686974207468652062756c6c277320657965'
    ans = '746865206b696420646f6e277420706c6179'

    result = xor(hex1, hex2)

    print(f"correct? {ans == result}), result: {result}")

if __name__ == '__main__':
    main()

    

"""
Single-byte XOR cipher
"""

def xor_single(data: bytes, key: int) -> bytes:
    return bytes([b ^ key for b in data])