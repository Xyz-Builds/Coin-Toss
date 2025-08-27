from time import sleep
from random import randint
import msvcrt
from sys import exit

print("Welcome to Coin Toss!")
sleep(2)

heads_streak = 0
tails_streak = 0
best_streak = 0

start = input("Type Start to begin: ").lower()
if start != "start":
    print("Exiting...")
    sleep(2)
    exit()

while True:
    rand = randint(1, 2)
    if rand == 1:
        print("Heads!")
        heads_streak += 1
        tails_streak = 0
        print("Streak:", heads_streak)
        best_streak = max(best_streak, heads_streak)
    else:
        print("Tails!")
        tails_streak += 1
        heads_streak = 0
        print("Streak:", tails_streak)
        best_streak = max(best_streak, tails_streak)

    cont = input("Type [Y] to continue / [X] to exit / [A] for auto : ").upper()

    if cont == "Y":
        continue
    elif cont == "X":
        print("Exiting...")
        sleep(2)
        print("Best streak was:", best_streak)
        break
    elif cont == "A":
        print("Auto mode starting... (Press ENTER to stop)")
        sleep(1)
        while True:
            rand = randint(1, 2)
            if rand == 1:
                print("Heads!")
                heads_streak += 1
                tails_streak = 0
                print("Streak:", heads_streak)
                best_streak = max(best_streak, heads_streak)
            else:
                print("Tails!")
                tails_streak += 1
                heads_streak = 0
                print("Streak:", tails_streak)
                best_streak = max(best_streak, tails_streak)

            sleep(1)

            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key == b'\r':
                    print("Auto mode stopped.")
                    print("Best streak was:", best_streak)
                    break
