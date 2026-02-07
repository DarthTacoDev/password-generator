import secrets
import pyperclip

password_length = int(input("Password length: ")) # input() always returns a string, so it must be converted for numbers

generated_password = secrets.token_urlsafe(password_length)
print(generated_password)

copy_to_keyboard = input("Would you like to copy to keyboard? (Y/N): ").strip().lower()

if copy_to_keyboard.lower() == "y":
    pyperclip.copy(generated_password)
    print("Copied to keyboard!")

input("\nPress enter to exit...")