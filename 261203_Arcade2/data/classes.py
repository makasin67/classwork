import arcade
from data.config import *
from pyglet.event import EVENT_HANDLE_STATE
from pyglet.graphics import Batch
import random
import math


class MyFirstArcadeGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=True)
        self.background_color = arcade.color.TEAL_GREEN
        self.keys_pressed = set()
        self.player = None
        self.balls = []
        self.score = 0
        self.game_time = 30
        self.batch = Batch()

    def setup(self):
        # Игрок
        self.player = {
            'x': SCREEN_WIDTH // 2,
            'y': SCREEN_HEIGHT // 2,
            'radius': 20,
            'color': arcade.color.BABY_POWDER,
            'speed': 500
        }

        # Таймер
        self.current_score = arcade.Text(f"Счет: {self.score}",
                                         10,
                                         SCREEN_HEIGHT - 30,
                                         arcade.color.BABY_PINK,
                                         20,
                                         batch=self.batch)

        self.current_time = arcade.Text(f"Время: {self.game_time}",
                                         SCREEN_WIDTH - 150,
                                         SCREEN_HEIGHT - 30,
                                         arcade.color.BABY_PINK,
                                         20,
                                         batch=self.batch)

        self.spawn_timer = arcade.schedule(self.spawn_ball, 1.5)
        self.game_timer = arcade.schedule(self.update_game_time, 1.0)

        # Начальные шарики (боты)

        self.balls = []
        for i in range(7):
            self.spawn_ball()

    def spawn_ball(self, delta_time=0):
        """Создает новый шарик"""
        r = random.randint(10, 20)
        ball = {
            'x': random.randint(r, SCREEN_WIDTH - r),
            'y': random.randint(r, SCREEN_HEIGHT - r),
            'radius': r,
            'color': arcade.types.Color.random(),
            'dx': random.uniform(-100, 100),
            'dy': random.uniform(-100, 100)
        }
        self.balls.append(ball)



    def update_game_time(self, delta_time):
        """Обновление игрового времени"""
        self.game_time -= 1
        if self.game_time <= 0:
            print(f"Игра окончена! Счет: {self.score}")
            arcade.close_window()
        # Изменение текущих объектов:
        self.current_score.text = f'Счет: {self.score}'
        self.current_time.text = f'Время: {self.score}'

    def on_key_press(self, symbol: int, modifiers: int) -> EVENT_HANDLE_STATE:
        self.keys_pressed.add(symbol)

    def on_key_release(self, symbol: int, modifiers: int) -> EVENT_HANDLE_STATE:
        if symbol in self.keys_pressed:
            self.keys_pressed.remove(symbol)

    def on_draw(self):
        self.clear()
        # Игрок
        arcade.draw_circle_filled(self.player['x'], self.player['y'], self.player['radius'], self.player['color'])
        # Рисуем шарики
        for ball in self.balls:
            arcade.draw_circle_filled(ball['x'], ball['y'],
                                      ball['radius'], ball['color'])

        # Интерфейс
        self.batch.draw()

    def on_update(self, delta_time: float) -> bool | None:
        # Движение игрока
        dx, dy = 0, 0
        if arcade.key.LEFT in self.keys_pressed or arcade.key.A in self.keys_pressed:
            dx -= self.player['speed'] * delta_time
        if arcade.key.RIGHT in self.keys_pressed or arcade.key.D in self.keys_pressed:
            dx += self.player['speed'] * delta_time
        if arcade.key.UP in self.keys_pressed or arcade.key.W in self.keys_pressed:
            dy += self.player['speed'] * delta_time
        if arcade.key.DOWN in self.keys_pressed or arcade.key.S in self.keys_pressed:
            dy -= self.player['speed'] * delta_time

        if dx != 0 and dy != 0:
            factor = 0.7071
            dx *= factor
            dy *= factor

        self.player['x'] += dx
        self.player['y'] += dy

        # Ограничение в пределах экрана
        r = self.player['radius']
        self.player['x'] = max(r, min(SCREEN_WIDTH - r, self.player['x']))
        self.player['y'] = max(r, min(SCREEN_HEIGHT - r, self.player['y']))

        # Движение шариков
        for ball in self.balls:
            ball['x'] += ball['dx'] * delta_time
            ball['y'] += ball['dy'] * delta_time

            # Отскок от стен
            if ball['x'] < ball['radius'] or ball['x'] > SCREEN_WIDTH - ball['radius']:
                ball['dx'] *= -1
            if ball['y'] < ball['radius'] or ball['y'] > SCREEN_HEIGHT - ball['radius']:
                ball['dy'] *= -1

            # Проверка столкновения с игроком
            dist_x = ball['x'] - self.player['x']
            dist_y = ball['y'] - self.player['y']
            distance = math.sqrt(dist_x ** 2 + dist_y ** 2)

            if distance < ball['radius'] + self.player['radius']:
                self.balls.remove(ball)
                self.score += int(30 / ball['radius'])  # Меньшие шарики дают больше очков
                self.player['radius'] += 2  # Игрок растёт


    def on_close(self) -> None:
        arcade.unschedule(self.spaw_timer)
        arcade.unschedule(self.game_timer)
        super().on_close()
