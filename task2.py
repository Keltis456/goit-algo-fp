import turtle
import sys


def draw_pythagoras_tree(t, branch_length, level):
    if level == 0:
        return

    t.forward(branch_length)

    t.left(45)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    t.right(90)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    t.left(45)
    t.backward(branch_length)


def main():
    print("=== Task 2: Pythagoras Tree Fractal ===\n")

    if len(sys.argv) > 1:
        try:
            level = int(sys.argv[1])
        except ValueError:
            print("Invalid argument. Using default level 10.")
            level = 10
    else:
        try:
            level = int(input("Enter recursion level (recommended 5-15): "))
        except ValueError:
            print("Invalid input. Using default level 10.")
            level = 10

    if level < 1:
        level = 1
    elif level > 20:
        print("Level too high, limiting to 20.")
        level = 20

    print(f"Drawing Pythagoras tree with recursion level: {level}")

    screen = turtle.Screen()
    screen.title(f"Pythagoras Tree - Level {level}")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.color("brown")
    t.pensize(2)

    t.penup()
    t.goto(0, -250)
    t.left(90)
    t.pendown()

    draw_pythagoras_tree(t, 100, level)

    t.hideturtle()
    print("Close the window to exit.")
    screen.mainloop()


if __name__ == "__main__":
    main()

