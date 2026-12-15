ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def caesar(text, shift, direction):
    if direction == "decode":
        shift * -1

    result = ""
    for character in text:
        if character in ALPHABET:
            position = ALPHABET.index(character)
            result += ALPHABET[position + shift]

    return result


print(caesar("hello world", 3, "encode"))
print(caesar("xyz", 3, "encode"))
print(caesar("khoor", 3, "decode"))