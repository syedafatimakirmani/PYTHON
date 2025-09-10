import random
import string
import unittest
from accounts import PasswordChecker


def generate_random_password(min_length=8, max_length=12):
    """Generate a random password with length between min_length and max_length"""
    characters = string.ascii_letters + string.digits + string.punctuation
    length = random.randint(min_length, max_length)
    return ''.join(random.choice(characters) for _ in range(length))


class TestPasswordChecker(unittest.TestCase):
    def test_random_passwords(self):
        # Generate 5 random passwords, all length >= 8
        test_passwords = [generate_random_password() for _ in range(5)]

        for pwd in test_passwords:
            checker = PasswordChecker(pwd)
            self.assertTrue(checker.is_valid(), f"Password failed: {pwd}")


if __name__ == "__main__":
    unittest.main()

