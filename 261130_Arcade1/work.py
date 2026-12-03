import arcade

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Smile Silence"


class MyGame(arcade.Window):
    def __init__(self, width, height, title, radius):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.WHITE)
        self.radius = radius

    def on_draw(self):
        """Этот метод отвечает за отрисовку содержимого окна"""
        self.clear()
        self.my = (255, 192, 0)
        arcade.draw.draw_circle_filled(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, self.radius, self.my)
        arcade.draw.draw_circle_filled(SCREEN_WIDTH / 2 + self.radius / 2, SCREEN_HEIGHT / 2 + self.radius / 2, 15,
                                       arcade.color.BLACK)
        arcade.draw.draw_circle_filled(SCREEN_WIDTH / 2 - self.radius / 2, SCREEN_HEIGHT / 2 + self.radius / 2, 15,
                                       arcade.color.BLACK)
        arcade.draw.draw_arc_outline(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, self.radius * 1.5, self.radius * 1.5,
                                     arcade.color.BLACK, 180, 0, self.radius * 0.05)


def setup_game(width=900, height=600, title="Smile Silence", radius=200):
    game = MyGame(width, height, title, radius)
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
