from turtle import Turtle
alignment = "center"
font = ("Courier", 24, "normal")

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("purple")
        self.penup()
        self.goto(0, 200)
        self.write(f"Score: {self.score}", align = alignment, font = font)
        self.hideturtle()
        
    def update(self):
        self.clear()
        self.score += 1
        self.write(f"Score: {self.score}", align = alignment, font = font)

    def game_over(self):
        self.goto(0,0)
        self.write(f"GAME OVER", align = alignment, font = font)        
    


