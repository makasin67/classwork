import arcade
from arcade.types import Color

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TITLE = "Color points"
COLORS = ['#ffc000', '#dc00a9', '#0065ac', '#22ad00']


class MyGame(arcade.Window):
    def __init__(self, width, height, title, colors):
        super().__init__(width, height, title)
        # Сохраните переданные цвета в атрибут класса
        self.colors = colors

    def setup(self):
        self.points = [0, 0]
        self.radius = 20
        self.col = 0

    def on_draw(self):
        self.clear()
        # В цикле отрисуйте все круги из self.points,
        # чередуя цвета из сохраненного списка
        self.col += 1
        if self.col == 4:
            self.col = 0

        palette = arcade.palette.get_default()  # Получаем текущую палитру
        color_index = palette.hex_to_index(self.colors[self.col])
        arcade.draw_circle_filled(self.points[-2], self.points[-1], self.radius, color_index)
        self.points = []


    def on_mouse_press(self, x, y, button, modifiers):
        # Добавьте координаты (x, y) в self.points
        self.points.append(x)
        self.points.append(y)


def setup_game(width=800, height=600, title="Color points", colors=None):
    # Если в функцию не передали список цветов, используйте COLORS по умолчанию
    game = MyGame(width, height, title, COLORS[:] if colors is None else colors)
    game.setup()
    return game


# Блок для вашего локального тестирования (необязателен для сдачи)
def main():
    game = setup_game()
    arcade.run()


if __name__ == "__main__":
    main()