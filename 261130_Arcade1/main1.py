import arcade


class MyFirstArcadeGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True)
        self.background_color = arcade.color.TEAL_GREEN

    def setup(self):
        # RGB котежи
        self.my_red = (255, 50, 50)
        self.my_green = (100, 255, 100)
        self.my_blue = (50, 100, 255)
        self.my_yellow = (255, 255, 150)
        self.my_transparent_purple = (200, 100, 255, 150)

        # Именнованые цвета
        self.fancy_color1 = arcade.color.ELECTRIC_PURPLE
        self.fancy_color2 = arcade.color.ELECTRIC_ULTRAMARINE
        self.fancy_color3 = arcade.color.DEEP_PINK

        # Свойства анимированного квадрата
        self.square_x = 100
        self.square_y = 100
        self.square_size = 50
        self.square_color = arcade.color.ALABAMA_CRIMSON
        self.square_speed_x = 100
        self.square_speed_y = 150

    def on_draw(self):
        self.clear()
        arcade.draw_rect_filled(arcade.rect.XYWH(self.square_x, self.square_y, self.square_size, self.square_size),
                                self.square_color)

    def on_update(self, delta_time: float) -> bool | None:
        self.square_x += self.square_speed_x * delta_time
        self.square_y += self.square_speed_y * delta_time
        if self.square_y > self.height or self.square_y < 0:
            self.square_speed_y *= -1
        if self.square_x > self.width or self.square_x < 0:
            self.square_speed_x *= -1


def main():
    game = MyFirstArcadeGame(800, 600, "Мой первый аркадный проект")
    game.setup()
    arcade.run()


if __name__ == '__main__':
    main()
