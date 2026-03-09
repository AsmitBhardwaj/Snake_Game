from turtle import Turtle

class SnakeExtend(Turtle):

    def extend(self):
        self.add_segment(self.segments[-1].pos)

    def add_segment(self, position):
        segment = Turtle("square")
        segment.color("white")
        segment.penup()
        segment.goto(position)
        self.segments.append(segment)
