import argparse
import sys


class EnigmaMachine:
    def __init__(self, rotor_order=None, reflector='B', plugboard_connections=None):
        if rotor_order is None:
            rotor_order = [0, 1, 2]
        if plugboard_connections is None:
            plugboard_connections = {}
        if len(rotor_order) != 3 or len(set(rotor_order)) != 3:
            raise ValueError("rotor_order must contain three different rotor numbers")
        if any(rotor not in range(3) for rotor in rotor_order):
            raise ValueError("rotor numbers must be between 0 and 2")

        self.rotors = [
            "EKMFLGDQVZNTOWYHXUSPAIBRCJ",  # Rotor I
            "AJDKSIRUXBLHWTMCQGZNPYFVOE",  # Rotor II
            "BDFHJLCPRTXVZNYEIWGAKMUSQO"   # Rotor III
        ]
        reflectors = {
            'B': "YRUHQSLDPXNGOKMIEBFZCWVJAT",
            'C': "FVPJIAOYEDRZXWGCTKUQSBNMHL"
        }
        reflector = reflector.upper()
        if reflector not in reflectors:
            raise ValueError("reflector must be B or C")

        self.reflector = reflectors[reflector]
        self.rotor_order = rotor_order
        self.rotor_positions = [0, 0, 0]
        self.plugboard = plugboard_connections

    def rotate_rotors(self):
        self.rotor_positions[0] = (self.rotor_positions[0] + 1) % 26
        if self.rotor_positions[0] == 0:
            self.rotor_positions[1] = (self.rotor_positions[1] + 1) % 26
            if self.rotor_positions[1] == 0:
                self.rotor_positions[2] = (self.rotor_positions[2] + 1) % 26

    def plugboard_swap(self, char):
        return self.plugboard.get(char, char)

    def forward_substitute(self, char, rotor, position):
        index = (ord(char) - ord('A') + position) % 26
        return chr((ord(rotor[index]) - ord('A') - position) % 26 + ord('A'))

    def backward_substitute(self, char, rotor, position):
        shifted_char = chr((ord(char) - ord('A') + position) % 26 + ord('A'))
        index = rotor.index(shifted_char)
        return chr((index - position) % 26 + ord('A'))

    def substitute(self, char):
        char = self.plugboard_swap(char)
        for i in range(len(self.rotor_order)):
            rotor_index = self.rotor_order[i]
            position = self.rotor_positions[rotor_index]
            char = self.forward_substitute(char, self.rotors[rotor_index], position)
        char = self.reflector[(ord(char) - ord('A')) % 26]
        for i in range(len(self.rotor_order) - 1, -1, -1):
            rotor_index = self.rotor_order[i]
            position = self.rotor_positions[rotor_index]
            char = self.backward_substitute(char, self.rotors[rotor_index], position)
        return self.plugboard_swap(char)

    def process_message(self, message):
        processed_message = ''
        for char in message:
            if char.isalpha():
                if char.upper() not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                    processed_message += char
                else:
                    self.rotate_rotors()
                    processed_char = self.substitute(char.upper())
                    processed_message += processed_char
            else:
                processed_message += char
        return processed_message

    def set_rotor_positions(self, positions):
        if len(positions) != 3:
            raise ValueError("Please provide positions for all three rotors.")
        if any(not isinstance(position, int) or position < 0 or position > 25 for position in positions):
            raise ValueError("Rotor positions must be integers between 0 and 25.")
        self.rotor_positions = list(positions)

def get_plugboard_connections(input_str):
    if isinstance(input_str, dict):
        return input_str

    connections = {}
    used = set()
    tokens = input_str.split()
    if not tokens:
        return connections

    if all(len(token) == 2 for token in tokens):
        pairs = tokens
    elif all(len(token) == 1 for token in tokens) and len(tokens) % 2 == 0:
        pairs = ["".join(tokens[index:index + 2]) for index in range(0, len(tokens), 2)]
    else:
        raise ValueError("Plugboard connections must be pairs such as 'AB CD' or 'A B C D'.")

    for pair in pairs:
        if len(pair) != 2:
            raise ValueError("Each plugboard connection must contain exactly two letters.")
        left, right = pair.upper()
        if left not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" or right not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            raise ValueError("Plugboard connections may contain only letters A-Z.")
        if left == right:
            raise ValueError("A letter cannot be connected to itself.")
        if left in used or right in used:
            raise ValueError("Each letter may appear in only one plugboard connection.")
        used.update((left, right))
        connections[left] = right
        connections[right] = left
    return connections

def build_parser():
    parser = argparse.ArgumentParser(
        description="Encrypt or decrypt a message with a simplified Enigma-style machine."
    )
    parser.add_argument("positions", nargs=3, type=int, metavar="POSITION",
                        help="initial rotor positions (0-25)")
    parser.add_argument("reflector", metavar="REFLECTOR", choices=("B", "C"),
                        help="reflector name")
    parser.add_argument("plugboard", metavar="PLUGBOARD",
                        help="space-separated letter pairs, for example 'A B C D'")
    parser.add_argument("message", metavar="MESSAGE",
                        help="message to process")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        plugboard_connections = get_plugboard_connections(args.plugboard)
        enigma = EnigmaMachine(reflector=args.reflector,
                               plugboard_connections=plugboard_connections)
        enigma.set_rotor_positions(args.positions)
    except ValueError as error:
        parser.error(str(error))

    result = enigma.process_message(args.message)
    print(result)
    return 0

if __name__ == "__main__":
    sys.exit(main())





