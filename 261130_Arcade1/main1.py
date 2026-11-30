import arcade
from pyglet.event import EVENT_HANDLE_STATE


class MyFirstArcadeGame(arcade.Window):
    def __init__(self, wight, height, title):
        super().__init__(wight, height, title, resizable=True)
        self.background_color = arcade.color.TEAL_GREEN

    def setup(self):
        #RGB котежи
        self.my_red = (255, 50, 50)
        self.my_green = (100, 255, 100)
        self.my_blue = (50, 100, 255)
        self.my_yellow = (255, 255, 150)
        self.my_transparent_purple = (200, 100, 255, 150)

        # Именнованые цвета
        self.fancy_color1 = arcade.color.ELECTRIC_PURPLE
        self.fancy_color2 = arcade.color.ELECTRIC_ULTRAMARINE
        self.fancy_color3 = arcade.color.DEEP_PINK


    def on_draw(self):
        self.clear()

        arcade.draw_point(100, 200, self.fancy_color3, 15)
        arcade.draw_line(50, 50, 400, 500,self.fancy_color2)
        arcade.draw_parabola_outline(500, 100, 400, 100, self.fancy_color1, 5, 180)
        arcade.draw_polygon_filled(((20, 20), (20, 50), (100, 200), (600, 200)), arcade.color.FELDSPAR)

def main():
    game = MyFirstArcadeGame(800, 600, "Мой первый аркадный проект")
    game.setup()
    arcade.run()

if __name__ == '__main__':
    main()