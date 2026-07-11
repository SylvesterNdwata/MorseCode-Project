def to_morse_code(word: str) -> str | None:
    morse_dict = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..', '9': '----.', '0': '-----'}
    
    morse_code = ""
    for char in word.upper():
        if char in morse_dict:
            morse_code += morse_dict[char]
        else:
            morse_code += char
            
    return morse_code.strip()


def main():
    print("Welcome to the morse code translator!")

    keep_translating = True

    while keep_translating:
        word = input("Enter a word to translate into morse code or type n to end: ")
        
        if word.lower() == "n":
            keep_translating = False
        else:
            translation = to_morse_code(word)
        
            print(f"The morse code for '{word}' is: {translation}")
        

if __name__ == "__main__":
    main()