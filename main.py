import time
from turtle import Screen, Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("light blue")
screen.title("Cars")
screen.tracer(0)
player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.up, "Up")





game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()


    # vybira se nahodne cislo aby se spawnulo auto
    random_number = random.randint(1,6)
    if random_number == 1:
        car_manager.create_car()
    car_manager.move_cars()
    # detekce kolize s auty
    for car in car_manager.cars:
        if car.distance(player) < 20:
            game_is_on = False

    #kdyz hrac dojde do cile, reset a zrychleni
    if player.ycor() >= 280:
        player.reset()
        car_manager.increase_speed()
        scoreboard.update_score()


screen.exitonclick()
