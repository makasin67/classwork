import arcade
from data.config import *
from pyglet.event import EVENT_HANDLE_STATE
from pyglet.graphics import Batch
import random
import math


class Hero(arcade.Window):
    def __init__(sel, width, height, title):
        super().__init__(width, height, title, resizable=Tru)
        self.width = width
        self.height = height
        self.texture = arcade.load_texture(':resources:/images/backgrounds/abstract_1.jpg')

        self.player_sprite = arcade.Sprite(":resources:/images/miami_synth_parallax/car/car-idle.png")
        self.player_sprite.center_x = SCREEN_WIDTH // 2
        self.player_sprite.center_y = SCREEN_HEIGHT // 2
        self.all_sprites = arcade.SpriteList()
        self.all_sprites.append(self.player_sprite)

        self.player_sprites = []
        for i in range(4):
            self.player_sprite = arcade.Sprite(f":resources:/images/miami_synth_parallax/car/car-running{i}.png")
            self.all_sprites.append(self.player_sprite)

        self.current_spite = 0
        self.sprite_change_time = 0
        self.sprite_change_delay = 0.1  # Задержка в секундах
        self.is_walking = False

    def update_animation(self, delta_time: float = 1 / 60):
        if self.is_walking:
            self.sprite_change_time += delta_time
            if self.sprite_change_time >= self.sprite_change_delay:
                self.sprite_change_time = 0
                self.current_spite += 1
                if self.current_spite >= len(self.all_sprites):
                    self.current_spite = 0
                self.player_sprite_current = self.player_sprites[self.current_sprite]
        else:
            self.player_sprite_current = self.player_sprite

    def update(self, delta_time):
        old_x = self.center_x
        old_y = self.center_y

        self.center_x += 50 * delta_time
        self.center_y += 50 * delta_time
        self.center_x = max(self.width / 2, min(SCREEN_WIDTH - self.width/2, self.center_x))
        self.center_y = max(self.height / 2, min(SCREEN_WIDTH - self.width / 2, self.center_x))

class MyGame(arcade.Window):
    def __init__(self):
        super().__init__(width, height, title, resizable=Tru)
        self.width = width
        self.height = height
        self.texture = arcade.load_texture(':resources:/images/backgrounds/abstract_1.jpg')

    def setup(self):
        self.player_list = arcade.SpriteList()
        self.wall_list = arcade.SpriteList()

        self.player = Hero()
        self.player_list.append(self.player)

    def on_draw(self):
        self.clear()
        arcade.draw_texture_rect(self.texture,
                                 arcade.rect.XYWH(self.width // 2, self.height // 2, self.width, self.height))
        self.all_sprites.draw()

    def on_close(self) -> None:
        arcade.unschedule(self.spaw_timer)
        arcade.unschedule(self.game_timer)
        super().on_close()

