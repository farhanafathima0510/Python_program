""" Project name : Python Escape room game
    Description: Crack the puzzles, unlock the doors and escape through python logic """



import random

max_lives=3        #Life of the player


def intro():
    print("Welcome to Escape room game")
    print("Solve the challenges using python to escape")

#door1
def door1_math_puzzle():
    guess=24
    answer=int(input("Door 1: What is 10*2+5-1? "))

    if answer == guess:
        print("Correct answer \nDoor 1 Unlocked!")
        return True
    else:
        print("Wrong answer")
        return False

#door2
def door2_mystery_word(attempts=2):

    tries=0
    secret = "mystery"

    while tries<attempts:
       answer= input("Door 2: Guess the secret word 13+25+19+20+5+18+25 is ").lower()

       if answer == "":
        continue
        # Skip the loop

       if answer == secret:
        print("Correct answer")
        print("Door 2 Unlocked!")
        return True

       tries+=1
       print("Wrong answer")

    print("Out of attempts! Door 2 remains locked.")
    return False

#door3
def door3_guess_one(start=1,end=10):

    lucky= random.randint(start,end)

    for i in range (2):
        answer=int(input(f"Door 3: Select a lucky number between {start} and {end} "))

        if answer == lucky:
            print ("Correct answer")
            print("Door 3 Unlocked!")
            return True

        print("Wrong answer")

    print("Out of attempts! Door 3 remains locked.")
    return False

#door4
def door4_exit_room():
    print("You have reached the exit.Game over!")



def reward_badge(*badges):
    """Arbitrary badges"""
    return random.choice (badges)


def escape_room():
    """ Main game """

    lives = max_lives
    collected_badges = set()

    while lives > 0:
       print("\nChoose a door:")
       print('1.Math door')
       print('2.Mystery door')
       print('3.Lucky door')
       print('4.Exit door')

       choice = input("Enter your choice (1,2,3,4) : ")

       if choice =='1':
           if door1_math_puzzle():
               collected_badges.add(reward_badge('Logic Master','Math whiz'))
           else:
                lives -=1


       elif choice == '2':
            if door2_mystery_word():
               collected_badges.add(reward_badge('Word wizard','Code breaker'))
            else:
               lives -=1


       elif choice == '3':
            if door3_guess_one():
               collected_badges.add(reward_badge('Lucky star','Risk taker'))
            else:
                lives -=1


       elif choice == '4':
            door4_exit_room()
            print(f"Lives left: {lives}")
            print(f"Collected badges: {collected_badges}")
            break


       print(f"Lives left: {lives}")
       print(f"Collected badges: {collected_badges}")

       if lives == 0:
            print("You have lost all lives.")


    print("🏆 Escape room ended! Thanks for playing!")


def main():
    #Calling all functions

    intro()
    escape_room()

main()



















