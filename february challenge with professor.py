alphabet = "abcdefghijklmnopqrstuvwxyz"
vowel = "aeiou"
message = ""
with open("secret.txt") as f:
    for line in f:
        #print(line) #instead of print, you should start decoding
    vowel_count = 0
    for v in vowel:
        vowel_count = vowel_count + line.count(V)
    message = message + alphabet[vowel_count]
print(message)