from random import randint
from clock import Clock
import re
import os
from settings import LOAD_PATH

def load_streak(path):
    if os.path.exists(path):
        with open(path) as streak_file:
            return int(streak_file.read())
    
    streak = 0
    with open(path, "w") as streak_file:
        streak_file.write(str(streak))
    return streak

def save_streak(path, new_streak):
    with open(path, "w") as streak_file:
        streak_file.write(str(new_streak))


    

def main():
    highest_streak = load_streak(LOAD_PATH)
    streak = 0
    clock = Clock(18, 80, 40)
    os.system("clear")

    while True:
        print(f"Your highest streak is: {highest_streak}")
        hour = randint(1, 12)
        minute = randint(0, 59)
        clock.set_clock(hour, minute)
        clock.print_grid()

        while True:
            guess = input("Enter the time shown: ")
            if re.match(r"^(0?[1-9]|1[0-2]):[0-5][0-9]$", guess):
                h_guess, m_guess = [int(n) for n in guess.split(":")]
                if h_guess == hour:
                    if m_guess == minute: 
                        os.system("clear")
                        print("Correct!")
                        streak += 1
                        if streak > highest_streak:
                            print(f"New Highest Streak: {streak}!")
                            highest_streak = streak
                            save_streak(LOAD_PATH, streak)
                        print("Let's try another")
                        break
                    if m_guess >= minute - 2 and m_guess <= minute + 2:
                        os.system("clear")
                        print(f"We were looking for {hour:02d}:{minute:02d} but close enough!")
                        streak += 1
                        if streak > highest_streak:
                            print(f"New Highest Streak: {streak}!")
                            highest_streak = streak
                            save_streak(LOAD_PATH, streak)
                        print("Let's try another")
                        break
                print("That's not quite right. Try again...")
                streak = 0
            else:
                print("Invalid format. Please use HH:MM")



if __name__ == "__main__":
    main()
