from turtle import Turtle
starting_positions = [(0,0), (-20,0), (-40,0)]
move_distance = 20
#directions
up = 90
down = 270
right = 0
left = 180
#create a snake
class Snake:

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for position in starting_positions:
            segment = Turtle("square")
            segment.color("white")
            segment.penup()
            segment.goto(position)
            self.segments.append(segment)

    def move(self):
        for seg_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(20)

    def up(self):
        if self.head.heading() != down:
            self.segments[0].setheading(up)

    
    def down(self):
        if self.head.heading() != up:
            self.segments[0].setheading(270)
    
    def right(self):
        if self.head.heading() != left:
            self.segments[0].setheading(0)
    
    def left(self):
        if self.head.heading() != right:
            self.segments[0].setheading(180)

    def extend(self):
        self.add_segment(self.segments[-1].pos())

    def add_segment(self, position):
        segment = Turtle("square")
        segment.color("white")
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)