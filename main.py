from random import randint
from canvas import Canvas


def main():

    hour = randint(1, 12)
    minute = randint(0, 59)
    canvas = Canvas(80, 40)
    canvas.draw_circle((40, 20), 18, 12)
    canvas.draw_line(40, 20, 39, 25)
    canvas.print_grid()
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
