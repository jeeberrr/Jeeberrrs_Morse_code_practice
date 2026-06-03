import numpy
import sounddevice as sounddev
import random
import time

#constants
charset: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
charset_morse: str = ".-/ "

audio_stream = sounddev.OutputStream(samplerate = 44100, channels = 1, dtype = 'float32')
audio_stream.start()

freq: int = 440
dot_len: int = 60
dash_len: int = dot_len * 3
letter_spacing: float = 0.180
word_spacing: float = 0.420

ascii_morse_switch = {
    'A': ".-",
    'B': "-...",
    'C': "-.-.",
    'D': "-..",
    'E': ".",
    'F': "..-.",
    'G': "--.",
    'H': "....",
    'I': "..",
    'J': ".---",
    'K': "-.-",
    'L': ".-..",
    'M': "--",
    'N': "-.",
    'O': "---",
    'P': ".--.",
    'Q': "--.-",
    'R': ".-.",
    'S': "...",
    'T': "-",
    'U': "..-",
    'V': "...-",
    'W': ".--",
    'X': "-..-",
    'Y': "-.--",
    'Z': "--..",
    '0': "-----",
    '1': ".----",
    '2': "..---",
    '3': "...--",
    '4': "....-",
    '5': ".....",
    '6': "-....",
    '7': "--...",
    '8': "---..",
    '9': "----.",
    ' ': "/"
}
morse_ascii_switch = {value: key for key, value in ascii_morse_switch.items()}

commom_wordlist = [ "you", "to", "hey", "what", "can", "yes", "no", "thanks", "thank", "tks",
                   "fb", "ga", "ge", "gm", "om", "rig", "ant", "wx", "73", "rst", "whats",
                   "my", "kn", "bt", "cq", "qrl", "qro", "qrp", "qrz", "qsl", "qth", "op",
                   "name", "qth", "age", "pwr", "watts", "cu", "cul" ]

def play_tone(frequency: int, duration: int):
    sample_rate = 44100
    dur_sec = duration / 1000

    t = numpy.linspace(0, dur_sec, int(sample_rate * dur_sec), endpoint = False)
    audio = numpy.sin(2 * numpy.pi * frequency * t).astype(numpy.float32)

    audio_stream.write(audio)

def ascii_to_morse(string: str) -> str:
    formatted = string.upper();
    endstring: str = ""
    for char in formatted:
        endstring += ascii_morse_switch.get(char, "") + ' ';

    return endstring

def morse_to_ascii(string: str) -> str:
    formatted = string.split()
    endstring: str = ""

    for char in formatted:
        endstring += morse_ascii_switch.get(char, " <err> ")

    return endstring

def play_morse(morse_str: str) -> None:
    for char in morse_str:
        match char:
            case '.':
                play_tone(freq, dot_len)
            case '-':
                play_tone(freq, dash_len)
            case '/':
                time.sleep(word_spacing)
                continue
            
        time.sleep(letter_spacing)

def random_letters(number: int) -> None:
    while True:
        mainstr: str = ""
        for i in number:
            mainstr += random.choice(charset)
       
        while True:
            play_morse(ascii_to_morse(mainstr))
            user_input = input("What was played? [type replay to re-hear or exit to exit]: ")

            match user_input.upper():
                case text if text == mainstr:
                    print("Correct! New letter(s) loading...")
                    break
                case "REPLAY":
                    print ("Replaying...")
                case "EXIT":
                    break
                case _:
                    print("Failed, try again! Generating new letter(s)...")
                    break
        if user_input.lower() == "exit":
            break

def common_words(number: int) -> None:
    while True:
        mainstr = random.choice(common_wordlist)

        while True:
            play_morse(ascii_to_morse(mainstr))
            user_input = input("What was played? [type replay to re-hear or exit to exit]: ")

            match user_input.upper():
                case text if text == mainstr:
                    print("Correct! New word(s) loading...")
                    break
                case "REPLAY":
                    print("Replaying...")
                case "EXIT":
                    break
                case _:
                    print("Failed, try again! Generating new word(s)...")
                    break
        if user_input.lower() == "exit":
            break

def is_morse(string: str) -> bool:
    for char in string:
        if not char in charset_morse:
            return False

    return True

def translate() -> None:
    while True:
        mainstr: str = input("Enter thing to translate [exit to exit]: ")

        if mainstr.lower() == "exit":
            break
        
        if is_morse(mainstr):
            print(morse_to_ascii(mainstr))
        else:
            morse_str = ascii_to_morse(mainstr)
            print(morse_str)
            play_morse(morse_str)

def settings():
    while True:
        options_unsplit = input("Option [help to see options]: ")
        options = options_unsplit.split()

        match options[0].lower():
            case "help":
                helpscreen("settings")
            case "dotsize":
                try:
                    dot_len = int(options[1])
                except:
                    print("Operation failed: not an integer")
            case "letterspace":
                try:
                    letter_spacing = int(options[1]) / 1000
                except:
                    print("Operation failed: not an integer")
            case "wordspace":
                try:
                    word_spacing = int(options[1]) / 1000
                except:
                    print("Operation failed: not an integer")
            case "exit":
                break
            case _:
                print("Invalid option")

def helpscreen(option: str): 
    if option == "main":
        print("""Options:
    help: prints this screen
    settings: goes to settings menu
    translate: goes to translation menu so you can translate letters to morse and vice versa
    common [x]: lets you listen to a certain ammount (x) of common words
    random [x]: lets you listen to a certain ammount (x) of random letters"""
              )
    elif option == "settings":
        print(f"""Options:
    help: prints this screen
    exit: exits settings
    dotsize [x]: sets dot length to x in ms (dash is proportianal to dot) [currently {dot_len}]
    letterspace [x]: sets spacing between letters to x in ms [currently {letter_spacing * 1000}]
    wordspace [x]: sets spacing between words to x in ms [currently {word_spacing * 1000}]"""
              )

if __name__ == "__main__":
    print("Welcome to Jeeberrr's morse practice!")
    while True:
        options_unsplit = input("Enter Option [help to see options]: ")
        options = options_unsplit.split()

        match options[0].lower():
            case "help":
                helpscreen("main")
            case "common":
                common_words(int(options[1]))
            case "random":
                random_letters(int(options[1]))
            case "translate":
                translate()
            case "settings":
                settings()
            case _:
                print("Unknown option, use help if you dont know")


