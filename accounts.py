class PasswordChecker:
    def __init__(self, password):
        self.password = password

    def is_valid(self):
        """Return True if password length >= 8, else False"""
        return len(self.password) >= 8


# 🔹 Example usage
pwd1 = PasswordChecker("hello123")
print(pwd1.is_valid())   # True

pwd2 = PasswordChecker("hi")
print(pwd2.is_valid())   # False

