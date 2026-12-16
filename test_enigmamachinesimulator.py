import subprocess
import sys
import unittest

from enigmamachinesimulator import EnigmaMachine, get_plugboard_connections


class EnigmaMachineTests(unittest.TestCase):
    def make_machine(self):
        machine = EnigmaMachine(
            reflector="B",
            plugboard_connections=get_plugboard_connections("A B C D"),
        )
        machine.set_rotor_positions([0, 0, 0])
        return machine

    def test_message_round_trips(self):
        machine = self.make_machine()
        encrypted = machine.process_message("Hello, world!")

        machine.set_rotor_positions([0, 0, 0])
        decrypted = machine.process_message(encrypted)

        self.assertEqual(decrypted, "HELLO, WORLD!")

    def test_preserves_non_letter_characters(self):
        machine = self.make_machine()
        result = machine.process_message("A-123 B?")

        self.assertIn("-", result)
        self.assertIn("123", result)
        self.assertIn("?", result)

    def test_invalid_plugboard_is_rejected(self):
        with self.assertRaises(ValueError):
            get_plugboard_connections("A A")
        with self.assertRaises(ValueError):
            get_plugboard_connections("A B A C")

    def test_invalid_rotor_positions_are_rejected(self):
        machine = EnigmaMachine()

        with self.assertRaises(ValueError):
            machine.set_rotor_positions([0, 26, 0])

    def test_cli_round_trip(self):
        encryption = subprocess.run(
            [
                sys.executable,
                "enigmamachinesimulator.py",
                "0",
                "0",
                "0",
                "B",
                "A B",
                "HELLO",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        encrypted = encryption.stdout.strip()

        decryption = subprocess.run(
            [
                sys.executable,
                "enigmamachinesimulator.py",
                "0",
                "0",
                "0",
                "B",
                "A B",
                encrypted,
            ],
            check=True,
            capture_output=True,
            text=True,
        )

        self.assertEqual(decryption.stdout.strip(), "HELLO")


if __name__ == "__main__":
    unittest.main()
