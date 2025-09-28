# Author: Megan Wells
# Email: meganwells@umass.edu
# Spire ID: 34280503

import random
def get_guess():
    guess = input("What word is this?: ")
    return guess[0:5].upper()


def print_word(word):
    print(' '.join(word))


def exact_match_compare(sol,guess):
    result = ''
    for m in range(len(sol)):
        if sol[m] == guess[m]:
            result += '🟢'
        else: 
            result += '🔴'
    return result


def one_turn(sol):
    guess = get_guess()
    print_word(guess)
    match = exact_match_compare(sol, guess)
    print(match)
    if guess == sol:
        print("Congratulations!")
        exit()


def make_solution():
    sols = ["WHICH", "THEIR", "THERE", "WOULD", "OTHER", "THESE", "ABOUT", "FIRST", "COULD", "AFTER"]
    return random.choice(sols)



    

   



