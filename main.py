from random import randint
from clock import Clock
import re

def main():
    clock = Clock(18, 80, 40)

    while True:
        hour = randint(1, 12)
        minute = randint(0, 59)
        clock.set_clock(hour, minute)
        clock.print_grid()

        while True:
            guess = input("Enter the time: ")
            if re.match(r"^(0?[1-9]|1[0-2]):[0-5][0-9]$", guess):
                h_guess, m_guess = [int(n) for n in guess.split(":")]
                if h_guess == hour:
                    if m_guess == minute: 
                        print("Correct!")
                        print("Let's try another")
                        break
                    if m_guess >= minute - 2 and m_guess <= minute + 2:
                        print(f"Close Enough! We were looking for {hour:02d}:{minute:02d}")
                        print("Let's try another")
                        break
                print("That's not quite right. Try again...")
            else:
                print("Invalid format. Please use HH:MM")



if __name__ == "__main__":
    main()
