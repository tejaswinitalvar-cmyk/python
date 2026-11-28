# Caesar Cipher Encryption using python programming language

def caesar_cipher(message, shift):
    result = ""

    for char in message:
        if char.isalpha():
            if char.isupper():
                base = ord('A')
            else:
                base = ord('a')

            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        else:
            result += char

    return result


print("Welcome to Caesar Cipher!")

print("1. Encrypt Message")
print("2. Decrypt Message")

choice = input("Enter your choice: ")

message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

if choice == "1":
    encrypted = caesar_cipher(message, shift)
    print("Encrypted Message:", encrypted)

elif choice == "2":
    decrypted = caesar_cipher(message, -shift)
    print("Decrypted Message:", decrypted)

else:
    print("Invalid choice!")
