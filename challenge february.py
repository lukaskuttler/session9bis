vowels = "aeiouAEIOU"
alphabet = "abcdefghijklmnopqrstuvwxyz"

decoded_message = ""

with open("secret.txt", "r") as file:
    for line in file:
        # count vowels in the line
        vowel_count = sum(1 for char in line if char in vowels)

        # map count to character
        if vowel_count == 0:
            decoded_message += " "
        elif 1 <= vowel_count <= 26:
            decoded_message += alphabet[vowel_count - 1]

print(decoded_message)

