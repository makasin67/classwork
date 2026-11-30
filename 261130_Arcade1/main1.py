import arcade
from pyglet.event import EVENT_HANDLE_STATE


class MyFirstArcadeGame(arcade.Window):
    def __init__(self, wight, height, title):
        super().__init__(wight, height, title, resizable=True)
        self.background_color = arcade.color.TEAL_GREEN

    def setup(self):
        pass

    def on_draw(self):
        self.clear()

def main():
    game = MyFirstArcadeGame(800, 600, "Мой первый аркадный проект")
    game.setup()
    arcade.run()

if __name__ == '__main__':
    main()