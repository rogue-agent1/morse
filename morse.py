#!/usr/bin/env python3
"""morse - Morse code encoder, decoder, and trainer.

Convert text to/from Morse code, generate audio tones. Zero dependencies.
"""

import argparse
import struct
import sys
import wave
import math

MORSE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.', '.': '.-.-.-', ',': '--..--', '?': '..--..',
    "'": '.----.', '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
    '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-', '+': '.-.-.',
    '-': '-....-', '_': '..--.-', '"': '.-..-.', '$': '...-..-', '@': '.--.-.',
}
REVERSE = {v: k for k, v in MORSE.items()}


def cmd_encode(args):
    text = args.text.upper()
    words = text.split()
    coded = []
    for word in words:
        chars = [MORSE.get(c, '?') for c in word]
        coded.append(" ".join(chars))
    result = " / ".join(coded)
    print(result)


def cmd_decode(args):
    words = args.morse.strip().split(" / ")
    decoded = []
    for word in words:
        chars = word.strip().split()
        decoded.append("".join(REVERSE.get(c, '?') for c in chars))
    print(" ".join(decoded))


def cmd_table(args):
    print("  Char  Morse")
    print("  " + "-" * 20)
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        print(f"    {ch}    {MORSE[ch]}")
    print()
    for ch in "0123456789":
        print(f"    {ch}    {MORSE[ch]}")


def cmd_audio(args):
    text = args.text.upper()
    freq = args.freq or 700
    wpm = args.wpm or 15
    sample_rate = 44100

    dot_duration = 1.2 / wpm
    dash_duration = dot_duration * 3
    gap_duration = dot_duration
    char_gap = dot_duration * 3
    word_gap = dot_duration * 7

    samples = []

    def tone(duration):
        n = int(sample_rate * duration)
        for i in range(n):
            val = math.sin(2 * math.pi * freq * i / sample_rate)
            samples.append(int(val * 32767 * 0.8))

    def silence(duration):
        n = int(sample_rate * duration)
        samples.extend([0] * n)

    words = text.split()
    for wi, word in enumerate(words):
        for ci, ch in enumerate(word):
            code = MORSE.get(ch)
            if not code:
                continue
            for si, symbol in enumerate(code):
                if symbol == '.':
                    tone(dot_duration)
                elif symbol == '-':
                    tone(dash_duration)
                if si < len(code) - 1:
                    silence(gap_duration)
            if ci < len(word) - 1:
                silence(char_gap)
        if wi < len(words) - 1:
            silence(word_gap)

    out = args.output or "morse.wav"
    with wave.open(out, 'w') as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(struct.pack(f'<{len(samples)}h', *samples))

    duration = len(samples) / sample_rate
    print(f"  Written: {out} ({duration:.1f}s, {len(samples)} samples)")


def cmd_stats(args):
    text = args.text.upper()
    total_dots = 0
    total_dashes = 0
    total_chars = 0
    for ch in text:
        if ch == ' ':
            continue
        code = MORSE.get(ch, '')
        total_dots += code.count('.')
        total_dashes += code.count('-')
        total_chars += 1

    wpm = args.wpm or 15
    dot_time = 1.2 / wpm
    estimated = (total_dots * dot_time + total_dashes * dot_time * 3 +
                 (total_dots + total_dashes - total_chars) * dot_time +
                 (total_chars - 1) * dot_time * 3 +
                 text.count(' ') * dot_time * 7)

    print(f"  Characters: {total_chars}")
    print(f"  Dots: {total_dots}")
    print(f"  Dashes: {total_dashes}")
    print(f"  Dot ratio: {total_dots/(total_dots+total_dashes)*100:.0f}%")
    print(f"  Est. duration: {estimated:.1f}s at {wpm} WPM")


def main():
    p = argparse.ArgumentParser(description="Morse code toolkit")
    sub = p.add_subparsers(dest="cmd")

    ep = sub.add_parser("encode", help="Text to Morse")
    ep.add_argument("text")

    dp = sub.add_parser("decode", help="Morse to text")
    dp.add_argument("morse")

    sub.add_parser("table", help="Show Morse code table")

    ap = sub.add_parser("audio", help="Generate Morse audio")
    ap.add_argument("text")
    ap.add_argument("-o", "--output", default="morse.wav")
    ap.add_argument("-f", "--freq", type=int, default=700)
    ap.add_argument("-w", "--wpm", type=int, default=15)

    sp = sub.add_parser("stats", help="Morse statistics")
    sp.add_argument("text")
    sp.add_argument("-w", "--wpm", type=int, default=15)

    args = p.parse_args()
    if not args.cmd:
        p.print_help()
        sys.exit(1)
    {"encode": cmd_encode, "decode": cmd_decode, "table": cmd_table,
     "audio": cmd_audio, "stats": cmd_stats}[args.cmd](args)


if __name__ == "__main__":
    main()
