import arcade
from data.config import *
from data.classes import MyGame2



def main():
    game = MyGame2(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == '__main__':
    main()
