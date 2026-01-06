import turtle

ekran=turtle.Screen()
ekran.bgcolor("red")

kalem=turtle.Turtle()

kalem.pensize(5)
kalem.color("white")
kalem.up()
kalem.goto(-100,100)
kalem.down()

for i in range(5):
    kalem.forward(100)
    kalem.right(144)
kalem.up
kalem.goto(-250,0)
kalem.down
kalem.begin_fill()
kalem.circle(100)
kalem.end_fill()

"""
for i in range(16):

    for k in range(8):
        kalem.forward(100)
        kalem.right(45)
    kalem.right(10)
    kalem.circle(50)
kalem.speed(10)"""






turtle.done()