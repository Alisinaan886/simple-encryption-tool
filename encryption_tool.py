def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Encrypt only letters
            shift_amount = shift % 26
            if char.islower():
                result += chr((ord(char) - 97 + shift_amount) % 26 + 97)
            elif char.isupper():
                result += chr((ord(char) - 65 + shift_amount) % 26 + 65)
        else:
            result += char  # Keep spaces, numbers, symbols the same
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

print("=== Simple Encryption & Decryption Tool ===")
choice = input("Do you want to Encrypt (E) or Decrypt (D)? ").upper()

message = input("Enter your message: ")
shift = int(input("Enter shift number (1-25): "))

if choice == "E":
    encrypted_text = encrypt(message, shift)
    print("Encrypted Message:", encrypted_text)
elif choice == "D":
    decrypted_text = decrypt(message, shift)
    print("Decrypted Message:", decrypted_text)
else:
    print("Invalid choice. Please enter E or D.")
