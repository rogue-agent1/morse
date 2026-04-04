# morse

Morse code encoder, decoder, audio generator, and statistics.

## Usage

```bash
python3 morse.py encode "HELLO WORLD"
python3 morse.py decode ".... . .-.. .-.. ---"
python3 morse.py audio "SOS" -o sos.wav -w 20
python3 morse.py table
python3 morse.py stats "THE QUICK BROWN FOX"
```

## Features

- Text to Morse and back
- WAV audio generation with configurable WPM and frequency
- Full alphanumeric + punctuation support
- Reference table
- Transmission time estimation
- Zero dependencies
