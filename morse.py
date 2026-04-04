#!/usr/bin/env python3
"""morse - Morse code encoder/decoder with audio timing and signal visualization."""
import sys

CODE = {'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....',
        'I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.',
        'Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-',
        'Y':'-.--','Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-',
        '5':'.....','6':'-....','7':'--...','8':'---..','9':'----.','.'  :'.-.-.-',
        ',':'--..--','?':'..--..','!':'-.-.--','/':'-..-.','@':'.--.-.','&':'.-...',
        ':':'---...',';':'-.-.-.','=':'-...-','+':'.-.-.','-':'-....-','_':'..__.',
        '"':'.-..-.','(':'-.--.',')':'-.--.-',"'":'.----.'}
DECODE = {v: k for k, v in CODE.items()}

def encode(text):
    words = text.upper().split()
    return ' / '.join(' '.join(CODE.get(c, '?') for c in w) for w in words)

def decode(morse):
    words = morse.strip().split(' / ')
    return ' '.join(''.join(DECODE.get(c, '?') for c in w.split()) for w in words)

def visualize(morse):
    lines = []
    for ch in morse:
        if ch == '.': lines.append('█')
        elif ch == '-': lines.append('███')
        elif ch == ' ': lines.append(' ')
        elif ch == '/': lines.append('   ')
    return ''.join(lines)

def timing(morse, wpm=20):
    dit = 1200 / wpm  # ms
    total = 0
    for i, ch in enumerate(morse):
        if ch == '.': total += dit
        elif ch == '-': total += dit * 3
        elif ch == ' ': total += dit * 3
        elif ch == '/': total += dit * 7
        if i + 1 < len(morse) and morse[i+1] not in ' /': total += dit
    return total

def cmd_encode(args):
    text = ' '.join(args) if args else sys.stdin.read().strip()
    m = encode(text)
    print(m)
    print(f"\nVisual: {visualize(m)}")
    print(f"Timing: {timing(m):.0f}ms at 20 WPM")

def cmd_decode(args):
    morse = ' '.join(args) if args else sys.stdin.read().strip()
    print(decode(morse))

def cmd_table(args):
    print(f"{'Char':<6} {'Morse':<10} {'Visual'}")
    print("-" * 30)
    for ch in sorted(CODE):
        m = CODE[ch]
        print(f"  {ch:<4} {m:<10} {visualize(m)}")

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print("Usage: morse.py <command> [text]\n\nCommands:\n  encode <text>    Text to Morse\n  decode <morse>   Morse to text\n  table            Show code table"); return
    cmds = {"encode": cmd_encode, "decode": cmd_decode, "table": cmd_table}
    cmd = sys.argv[1]
    if cmd in cmds: cmds[cmd](sys.argv[2:])
    else: print(f"Unknown: {cmd}")

if __name__ == "__main__": main()
