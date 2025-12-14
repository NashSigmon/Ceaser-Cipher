password = "Monster289!"
shift = 7

result = ""

# This code encrypts a password to uni-code"

for char in password:

    char_code = ord(char)
    new_char_code = char_code + shift

    new_char = chr(new_char_code)

    result = result + new_char
print(result)