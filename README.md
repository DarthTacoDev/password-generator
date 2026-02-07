# Password Generator

Simple password generator that creates a password, of which the length can be customized.

Built off of the secrets module: https://docs.python.org/3/library/secrets.html

Note: The actual generated password is not the exact length specified, due to the password being Base64 encoded, resulting in each byte being equivalent to ~1.3 characters.
