#!/usr/bin/env python3
"""morse - Morse code encoder/decoder. Zero deps."""
import sys

CODE = {'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.'}
DECODE = {v: k for k, v in CODE.items()}

def encode(text):
    return " / ".join(" ".join(CODE.get(c, '?') for c in word.upper()) for word in text.split())

def decode(morse):
    return " ".join("".join(DECODE.get(c, '?') for c in word.split()) for word in morse.split(" / "))

def main():
    if len(sys.argv) < 2:
        print("Usage: morse.py <encode|decode> <text>"); sys.exit(1)
    cmd = sys.argv[1]
    text = " ".join(sys.argv[2:])
    if cmd == "encode": print(encode(text))
    elif cmd == "decode": print(decode(text))
    else: print(f"Unknown: {cmd}")

if __name__ == "__main__":
    main()
