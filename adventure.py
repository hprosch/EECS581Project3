import game
import autoGuess
import json
from pathlib import Path
# Name(s): Daniel Van Dalsem
# Description: This file is the the holder for three helper functions for managing the dificulty of words in advernture mode
# Date: 11/25/2026
TIMES = 10


# Daniel Van Dalsem 11/25/2026
# Gets the difficulty of the word by repetedly getting the next possible best guess
# making sure to exclude already guessed words to prevent infinite loops
# returns the amount of required guesses
def getWordDifficullty(i: str) -> float:
    gameawnser = ""
    x = 0
    guesses = []
    while gameawnser != i:
        # get a list of all valid words if they are not already guessed
        available_guesses = [word for word in game.VALIDATION_LIST if word not in guesses]
        # get the next guess
        gameawnser = autoGuess.NextBest(
            guesses, i, game.ANSWER_LIST, available_guesses
        )
        # append that next guess to guesses
        guesses.append(gameawnser)
        x += 1
    return x


# Daniel Van Dalsem 11/25/2026
# Calculate the dificulty of all words by calling getWordDifficullty on them 10 times, then averaging the results
# skips words given to it already calculated
def calcDifficulty(anwsers: list[tuple[str, float]], onlyexisting: bool) -> list[tuple[str, float]]:
    # to make it easier later get all already existing ones directlly in a list
    existing = [x[0] for x in anwsers]
    # for all possable awnsers
    for i in game.ANSWER_LIST:
        # if its not already calculated and we are not skipping non-calculated
        if i not in existing and not onlyexisting:
            x = 0
            # calculate it 10 times and average it
            for _ in range(0, TIMES):
                x += getWordDifficullty(i)
            anwsers.append((i, x / TIMES))
    # sort the list by difficulty and return
    anwsers.sort(key=lambda tup: tup[1])
    return anwsers


CACHE_FILE = Path("./adventure_results.json")

# Daniel Van Dalsem 11/25/2026
# I looked up the json dumping and loading
# when calculating the list if interupted still write the text to the CACHE_FILE


def getDiffecullty(
    start: list[tuple[str, float]], onlyexisting=False
) -> list[tuple[str, float]]:

    results: list[tuple[str, float]] = start
    try:
        calcDifficulty(results, onlyexisting)
        CACHE_FILE.write_text(json.dumps(results))
    # keyboardinterrupt is the ctrl-c error
    except KeyboardInterrupt:
        CACHE_FILE.write_text(json.dumps(results))
    results.sort(key=lambda tup: tup[1])
    return results


# this is just to make running it nicer
# this is not run as part of the wordle application, only when run as its own file
# and it just pre generates the list
if __name__ == "__main__":
    game.LoadLists()
    if CACHE_FILE.exists():
        getDiffecullty(json.loads(CACHE_FILE.read_text()))
    else:
        getDiffecullty([])
