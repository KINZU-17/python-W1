def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            # Shift within the alphabet
            start = 65 if char.isupper() else 97
            result += chr((ord(char) + shift - start) % 26 + start)
        else:
            result += char
    print(result)

# Test case (Shift of 3)
caesar_encrypt("Hello World!", 3)  # Output: Khoor Zruog!