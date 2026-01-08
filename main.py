from random import randint
from clock import Clock

def main():

    hour = randint(1, 12)
    minute = randint(0, 59)
    clock = Clock(18, 80, 40)
    clock.set_clock(hour, minute)
    clock.print_grid()
    print(f"The time is {hour:02d}:{minute:02d}")

    while True:
        guess = input("Enter the time:")
        hour_guess, minute_guess = guess.split(":")
        if int(hour_guess) == hour and int(minute_guess) == minute:
            print("Correct!")
            break
        print("Wrong! Try again...")


if __name__ == "__main__":
    main()
