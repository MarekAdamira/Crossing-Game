from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10



class CarManager:
    def __init__(self):
        self.cars = []
        self.car_speed = STARTING_MOVE_DISTANCE




    def create_car(self):
            self.car = Turtle()
            self.car.shape("square")
            self.car.setheading(180)
            self.car.penup()
            self.car.goto(280, (random.randint(-250,250)))
            self.car.shapesize(stretch_len=2, stretch_wid=1)
            self.car.color(random.choice(COLORS))
            self.cars.append(self.car)


    def move_cars(self):
        for car in self.cars:
            car.forward(self.car_speed)

    def increase_speed(self):
        self.car_speed += MOVE_INCREMENT
