ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def caesar(text, shift, direction):
    if direction == "decode":
        shift = shift * -1

    result = ""
    for letter in text:
        if letter in ALPHABET:
            position = ALPHABET.index(letter)
            new_position = (position + shift) % 26
            result += ALPHABET[new_position]
        else:
            result += letter

    return result


def ask_direction():
    direction = input("Type encode or decode: ").strip().lower()
    while direction != "encode" and direction != "decode":
        print("Type encode or decode, spelled exactly.")
        direction = input("Type encode or decode: ").strip().lower()
    return direction


def ask_shift():
    while True:
        answer = input("Shift number: ")
        try:
            return int(answer)
        except ValueError:
            print("Type a whole number, like 3.")


def main():
    print("Robotics Club Clue Machine")
    again = "yes"

    while again == "yes":
        direction = ask_direction()
        message = input("Message: ").lower()
        shift = ask_shift()

        result = caesar(
            text=message,
            shift=shift,
            direction=direction
        )
        print(f"Result: {result}")

        again = input("Type yes to go again: ").strip().lower()

    print("Clue machine off.")


main()