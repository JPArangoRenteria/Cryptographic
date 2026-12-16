Here are # Cryptographic

A small, educational Python implementation of an Enigma-style rotor cipher.

> This is a simplified simulator for learning and experiments. It is not a
> production cryptographic system and should not be used to protect sensitive
> data.

## Features

- Three configurable rotors
- Reflectors B and C
- Optional plugboard pairs
- Preserves spaces, punctuation, and case (output is uppercase)
- A command-line interface with input validation

## Requirements

Python 3.9 or newer.

## Usage

Run the program from the repository directory:

```bash
python enigmamachinesimulator.py 0 0 0 B "A B C D" "HELLO WORLD"
```

Arguments are:

1. Three initial rotor positions, each from `0` to `25`
2. Reflector: `B` or `C`
3. Plugboard connections as space-separated letter pairs
4. Message to process

Use an empty string for no plugboard connections:

```bash
python enigmamachinesimulator.py 0 0 0 B "" "ATTACK AT DAWN"
```

The machine is symmetric. Reset it to the same rotor positions and provide
the encrypted text to decrypt it.

## Python API

```python
from enigmamachinesimulator import EnigmaMachine, get_plugboard_connections

settings = get_plugboard_connections("A B C D")
machine = EnigmaMachine(reflector="B", plugboard_connections=settings)
machine.set_rotor_positions([0, 0, 0])

encrypted = machine.process_message("HELLO WORLD")

machine.set_rotor_positions([0, 0, 0])
decrypted = machine.process_message(encrypted)

assert decrypted == "HELLO WORLD"
```
