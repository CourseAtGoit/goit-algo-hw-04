import turtle

def koch_snowflake(t, length, level):
    if level == 0:
        t.forward(length)
    else:
        length /= 3.0
        koch_snowflake(t, length, level - 1)
        t.left(60)
        koch_snowflake(t, length, level - 1)
        t.right(120)
        koch_snowflake(t, length, level - 1)
        t.left(60)
        koch_snowflake(t, length, level - 1)
        
def main():
    level = int(input("Enter the level of recursion for the Koch snowflake: "))
    length = 300  # Length of each side of the snowflake

    t = turtle.Turtle()
    t.speed(0)  # Set the turtle speed to the fastest
    t.penup()
    t.goto(-length / 2, length / (2 * 3**0.5))  # Position the turtle to start drawing
    t.pendown()

    for _ in range(3):
        koch_snowflake(t, length, level)
        t.right(120)

    turtle.done()
    
if __name__ == "__main__":    main()