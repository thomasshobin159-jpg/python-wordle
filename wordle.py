import random

# ANSI color codes for terminal background colors
GREEN = "\033[42m\033[30m"
YELLOW = "\033[43m\033[30m"
GRAY = "\033[100m\033[37m"
RESET = "\033[0m"

WORDS = [
    "STARS", "KINGS", "SNOWY", "CAROL", "SLEIG",
    "GIFTS", "LIGHT", "CHEER", "BELLS", "SANTA",
    "CLAUS", "MERRY", "ANGEL", "LIGHT", "CANDY",
    "CIDER", "ELVES", "JESUS", "MYRRH", "WHITE",
    "CHIME", "FAIRY", "LAMBS", "MUSIC", "JOLLY"
]

def check_guess(guess, target):
    """Evaluates the guess against the target word and returns colored tiles."""
    result = [""] * 5
    target_counts = {}

    # Count frequency of each letter in the target word
    for letter in target:
        target_counts[letter] = target_counts.get(letter, 0) + 1

    # First pass: Check for exact matches (Green)
    for i in range(5):
        if guess[i] == target[i]:
            result[i] = f"{GREEN} {guess[i]} {RESET}"
            target_counts[guess[i]] -= 1

    # Second pass: Check for wrong-position matches (Yellow) and misses (Gray)
    for i in range(5):
        if result[i] == "":
            if target_counts.get(guess[i], 0) > 0:
                result[i] = f"{YELLOW} {guess[i]} {RESET}"
                target_counts[guess[i]] -= 1
            else:
                result[i] = f"{GRAY} {guess[i]} {RESET}"

    return "".join(result)

def play_wordle():
    target_word = random.choice(WORDS)
    attempts = 6

    print("★ ★ ★ CHRISTMAS WORDLE ★ ★ ★")
    print("Guess the 5-letter 'Christmas-Themed' word in 6 tries.\n")

    for attempt in range(1, attempts + 1):
        while True:
            guess = input(f"Attempt {attempt}/{attempts}: ").strip().upper()
            if len(guess) == 5 and guess.isalpha():
                break
            print("Invalid input. Please enter a 5-letter word.")

        feedback = check_guess(guess, target_word)
        print(feedback + "\n")

        if guess == target_word:
            print(f"★ Congratulations! You guessed the word in {attempt} tries ★ ")
            input("\nPress Enter to exit...")
            return

    print(f"Game over! The correct word was ★ {target_word} ★")
    input("\nPress Enter to exit...")
    return

if __name__ == "__main__":
    play_wordle()
