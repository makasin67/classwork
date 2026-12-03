import arcade
from data.config import *
from data.classes import MyFirstArcadeGame



def main():
    game = MyFirstArcadeGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    game.setup()
    arcade.run()


if __name__ == '__main__':
    main()
