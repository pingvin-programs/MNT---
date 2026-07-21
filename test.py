import pygame as pg
import random


pg.init()


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

FPS = 60

main_font = pg.font.Font(None, 24)
title_font = pg.font.Font(None, 80)
button_font = pg.font.Font(None, 40)
timer_font = pg.font.Font(None, 24)
end_match_font = pg.font.Font(None, 100)


class Video:
    def __init__(self, screen, audio, update_callback_video = None):
        self.update_callback_video = update_callback_video
        self.screen = screen
        self.audio = audio
        self.full_screen = False
        self.screen_tupe = [(800, 600), (1024, 768), (1280, 720)]
        self.current_indx_screen_tupe = 0
        self.fps_spis = [30, 60, 90, 100, 120, 140, 160, 180, 210, 240, 280, 320, 360]
        self.fps_spis_index = 1

    def full_screen_swap(self):  # переключение фул экрана
        self.full_screen = not self.full_screen
        if self.full_screen:
            mode_screen = pg.FULLSCREEN
        else:
            mode_screen = 0
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), mode_screen)
        if self.update_callback_video:
            self.update_callback_video()


    def chouse_tupe_screen(self):  # изменение разрешения экрана
        global  SCREEN_WIDTH, SCREEN_HEIGHT
        self.current_indx_screen_tupe = (self.current_indx_screen_tupe + 1) % len(self.screen_tupe)
        SCREEN_WIDTH, SCREEN_HEIGHT = self.screen_tupe[self.current_indx_screen_tupe]
        if self.full_screen:
            mode_screen = pg.FULLSCREEN
        else:
            mode_screen = 0
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), mode_screen)
        if self.update_callback_video:
            self.update_callback_video()


    def chouse_fps(self):  # изменение fps
        global FPS
        self.fps_spis_index = (self.fps_spis_index + 1) % len(self.fps_spis)
        FPS = self.fps_spis[self.fps_spis_index]
        if self.update_callback_video:
            self.update_callback_video()


    def creat_vid_buttons(self, screen_width, screen_hight,sound=None, font=None):  # создание кнопок в настройках в разделе видео
        return [
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.35, screen_width * 0.4, screen_hight * 0.1, f"Полный экран: {'Вкл' if self.full_screen else 'Выкл'}", (100, 150, 230), (70, 130, 200), action=self.full_screen_swap, sound=sound, font=font),
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.5, screen_width * 0.4, screen_hight * 0.1, f"Pазрешение: {SCREEN_WIDTH}x{SCREEN_HEIGHT}", (100, 150, 230), (70, 130, 200), action=self.chouse_tupe_screen, sound=sound, font=font),
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.65, screen_width * 0.4, screen_hight * 0.1, f"FPS: {FPS}", (100, 150, 230), (70, 130, 200), action=self.chouse_fps, sound=sound, font=font)
        ]


class Voice:
    def __init__(self, update_callback = None):
        self.update_callback = update_callback
        self.settings = {
            "music_on": True,
            "music_volume": 0.5,
            "sound_on": True,
            "sound_volume": 0.5,
        }

        self.menu_music = "main_sound.mp3"
        self.game_tracks = ["energy_mus_1.mp3", "energy_mus_2.mp3", "energy_mus_3.mp3"]
        self.current_track_type = None

        self.click_sound = pg.mixer.Sound("buttons_voice.mp3")
        self.click_sound.set_volume(self.settings["sound_volume"])

        self.load_menu_music()


    def apply_settings(self):  # применияет текущие настройки звука
        if self.settings["music_on"]:  # музыка
            vol = self.settings["music_volume"]
        else:
            vol = 0
        pg.mixer.music.set_volume(vol)

        if self.settings["sound_on"]:
            vol = self.settings["sound_volume"]
        else:
            vol = 0
        self.click_sound.set_volume(vol)


    def load_menu_music(self):  # загрузка и запуск менюшной музыки
        pg.mixer.music.load(self.menu_music)
        self.current_track_type = "menu"
        self.apply_settings()
        pg.mixer.music.play(-1)


    def load_random_game_music(self):  # загрузка выбранной музыки для игры(те музыки когда идет матч)
        track = random.choice(self.game_tracks)
        pg.mixer.music.load(track)
        self.current_track_type = "game"
        self.apply_settings()
        pg.mixer.music.play(-1)


    def switch_to_game_music(self):  # переключение музыки на менюшную
        if self.current_track_type != "game":
            self.load_random_game_music()


    def switch_to_menu_music(self):  # переключение музыки на игровую
        if self.current_track_type != "menu":
            self.load_menu_music()


    def get_sound(self):  #  возвпащает звук нажатия на кнопку
        return self.click_sound


    def swap_music(self):  # включает или выключает музыку
        self.settings["music_on"] = not self.settings["music_on"]
        self.apply_settings()
        if self.update_callback:
            self.update_callback()


    def volme_music(self):  # устанавливает громкость музыки
        volumes = [0.0, 0.2, 0.5, 0.8, 1.0]
        current = self.settings["music_volume"]
        idx = (volumes.index(current) + 1) % len(volumes)
        self.settings["music_volume"] = volumes[idx]
        self.apply_settings()
        if self.update_callback:
            self.update_callback()


    def swap_sound(self):  # включает или выключает звуки
        self.settings["sound_on"] = not self.settings["sound_on"]
        self.apply_settings()
        if self.update_callback:
            self.update_callback()


    def volme_sound(self):  # устанавливает громкость звуков
        volumes = [0.0, 0.2, 0.5, 0.8, 1.0]
        current = self.settings["sound_volume"]
        idx = (volumes.index(current) + 1) % len(volumes)
        self.settings["sound_volume"] = volumes[idx]
        self.apply_settings()
        if self.update_callback:
            self.update_callback()


    def create_buttons(self, screen_width, screen_hight, sound=None, font=None):
        return [
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.25, screen_width * 0.37, screen_hight * 0.09, f"МУЗЫКА: {'ВКЛ' if self.settings['music_on'] else 'ВЫКЛ'}", (0, 200, 100) if self.settings['music_on'] else (180, 40, 40), (0, 230, 130) if self.settings['music_on'] else (220, 60, 60), action=self.swap_music, sound=sound, font=font),
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.37, screen_width * 0.37, screen_hight * 0.09, f"ГРОМКОСТЬ МУЗЫКИ: {int(self.settings['music_volume'] * 10)}/10", (100, 150, 230), (70, 130, 200), action=self.volme_music, sound=sound, font=font),
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.49, screen_width * 0.37, screen_hight * 0.09, f"ЗВУКИ: {'ВКЛ' if self.settings['sound_on'] else 'ВЫКЛ'}", (0, 200, 100) if self.settings['sound_on'] else (180, 40, 40), (0, 230, 130) if self.settings['sound_on'] else (220, 60, 60), action=self.swap_sound, sound=sound, font=font),
            Button(screen_width // 2 - (screen_width * 0.37 // 2), screen_hight * 0.61, screen_width * 0.37, screen_hight * 0.09, f"ГРОМКОСТЬ ЗВУКОВ: {int(self.settings['sound_volume'] * 10)}/10", (100, 150, 230), (70, 130, 200), action=self.volme_sound, sound=sound, font=font),
        ]


class Button:
    def __init__(self, x, y, width, height, text, color, hover_color, action=None, sound=None, font=None):
        self.rect = pg.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.action = action
        self.font = font
        self.sound = sound


    def draw(self, screen):
        mouse = pg.mouse.get_pos()
        is_hover = self.rect.collidepoint(mouse)
        if is_hover:
            current_color = self.hover_color
        else:
            current_color = self.color

        pg.draw.rect(screen, current_color, self.rect, border_radius=10)
        pg.draw.rect(screen, (255, 255, 255), self.rect, 2, border_radius=10)

        text_surf = self.font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)


    def is_clicked(self, event):  # проверяет нажата ли кнопка
        if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos) and self.action:
                if self.sound:
                    self.sound.play()
                self.action()


class Platform(pg.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        pg.sprite.Sprite.__init__(self)
        self.platform = pg.Surface((width, height))
        self.platform.fill(color)
        self.rect = self.platform.get_rect(center=(x, y))
        self.speed = 0


    def update(self, keys_up, keys_down):
        if keys_up:
            self.rect.y -= self.speed
        if keys_down:
            self.rect.y += self.speed
        if self.rect.top < 50:
            self.rect.top = 50  # граница сверху
        if self.rect.bottom > SCREEN_HEIGHT - 50:
            self.rect.bottom = SCREEN_HEIGHT - 50  # граница снизу


class Ball(pg.sprite.Sprite):
    def __init__(self, x, y, size=15, color=(255, 255, 255)):
        super().__init__()
        self.image = pg.Surface((size, size))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.speed_x = 5 * random.choice([-1, 1])
        self.speed_y = 5 * random.choice([-1, 1])
        self.size = size
        self.base_speed = 5
        self.max_speed = 20
        self.min_speed = 2

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        if self.rect.top < 50:
            self.rect.top = 50
            self.speed_y *= -1
            self.speed_y = self.change_speed(self.speed_y, umench_speed=True)
        elif self.rect.bottom > SCREEN_HEIGHT - 50:
            self.rect.bottom = SCREEN_HEIGHT - 50
            self.speed_y *= -1
            self.speed_y = self.change_speed(self.speed_y, umench_speed=True)

    def change_speed(self, speed, umench_speed=False):  #  увеличивает или уменьшает скорость
        if umench_speed:
            new_speed = abs(speed) - 0.3
        else:
            new_speed = abs(speed) + 0.5

        new_speed = max(self.min_speed, min(self.max_speed, new_speed))  # установка новой скорости (она не превысит 20)
        return new_speed if speed >= 0 else -new_speed

    def ball_speed_up_ot_platformi(self):  # величивает скорость мячика при ударе об платформу
        self.speed_x = self.change_speed(self.speed_x, umench_speed=False)
        self.speed_y = self.change_speed(self.speed_y, umench_speed=False)

    def reset(self, x, y):  # при голе спавнит мячик в центре и задает 1 из 4 случайных направлений
        self.rect.center = (x, y)
        self.speed_x = self.base_speed * random.choice([-1, 1])
        self.speed_y = self.base_speed * random.choice([-1, 1])


class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption("Ping-pong")
        self.setup()



    def setup(self):
        self.mode = "menu"
        self.audio = Voice(update_callback = self.update_voice_buttons)
        self.video = Video(screen=self.screen, audio=self.audio,update_callback_video= self.update_video_buttons)
        self.clock = pg.time.Clock()
        self.running = False
        self.left_platform  = None
        self.right_platform = None
        self.ball = None
        self.start_match = False
        self.end_match = False
        self.bot_napr = 1
        self.keys = {
            "p1_up": pg.K_w,
            "p1_down": pg.K_s,
            "p2_up": pg.K_UP,
            "p2_down": pg.K_DOWN,
        }
        self.wait_key = None
        self.podskazka = ""


        self.current_buttons = []
        self.menu_buttons = self.create_menu_buttons()
        self.mode_buttons = self.create_mode_buttons()
        self.settings_buttons = self.create_settings_buttons()
        self.voice_buttons = self.audio.create_buttons(SCREEN_WIDTH, SCREEN_HEIGHT,sound=self.audio.get_sound(), font=main_font)
        self.voice_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("settings"), sound=self.audio.get_sound(), font=button_font))

        self.video_buttons = self.video.creat_vid_buttons(SCREEN_WIDTH, SCREEN_HEIGHT, sound=self.audio.get_sound(), font=main_font)
        self.video_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("settings"), sound= self.audio.get_sound(), font=button_font))

        self.clavichi_buttons = self.create_clavichi_buttons()
        self.clavichi_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("settings"), sound= self.audio.get_sound(), font=button_font))

        self.select_buttons = self.create_select_buttons()
        self.select_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("mode_select"), sound= self.audio.get_sound(), font=button_font))

        self.current_buttons = self.menu_buttons
        self.run()



    def set_mode(self, mode):  # переключает режимы игры и меняет актив кнопки в соответствии с режимом
        self.mode = mode
        if mode == "menu":
            self.audio.switch_to_menu_music()
            self.current_buttons = self.menu_buttons
        elif mode == "mode_select":
            self.current_buttons = self.mode_buttons
        elif mode == "settings":
            self.current_buttons = self.settings_buttons
        elif mode == "voice_settings":
            self.current_buttons = self.voice_buttons
        elif mode == "video_settings":
            self.current_buttons = self.video_buttons
        elif mode == "clavichi_settings":
            self.current_buttons = self.clavichi_buttons
        elif mode == "select_game_node":
            self.current_buttons = self.select_buttons
        elif mode in ("game", "game_ez", "game_norm", "game_hard"):
            if mode == "game":
                self.match_start("mult")
            elif mode == "game_ez":
                self.match_start("ez")
            elif mode == "game_norm":
                self.match_start("norm")
            elif mode == "game_hard":
                self.match_start("hard")


    def run(self):
        self.running = True
        while self.running:
            self.clock.tick(FPS)
            self.event()
            self.update()
            self.draw()
        pg.quit()


    def event(self):  # обработка событий
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.running = False
            if event.type == pg.KEYDOWN:
                if self.wait_key:
                    self.keys[self.wait_key] = event.key
                    self.wait_key = None
                    self.podskazka = None
                    self.update_clavichi_buttons()
                if event.key == pg.K_ESCAPE:
                    if self.mode in ("mode_select", "settings", "game", "game_ez", "game_hard", "game_norm", "voice_settings", "video_settings", "clavichi_settings", "select_game_node"):
                        self.set_mode("menu")
            for button in self.current_buttons:
                button.is_clicked(event)


    def start_key_binding(self, key):  # ужен для переназначении клавиши
        self.wait_key = key
        self.podskazka = "Нажмите на клавишу для изменения"


    def create_menu_buttons(self):
        return[
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.3 // 2), SCREEN_HEIGHT * 0.35, SCREEN_WIDTH * 0.3, SCREEN_HEIGHT * 0.1, "ИГРАТЬ", (100, 150, 230), (70, 130, 200), action=lambda: self.set_mode("mode_select"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.3 // 2), SCREEN_HEIGHT * 0.5, SCREEN_WIDTH * 0.3, SCREEN_HEIGHT * 0.1, "НАСТРОЙКИ", (150, 150, 150), (120, 120, 120), action=lambda: self.set_mode("settings"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.3 // 2), SCREEN_HEIGHT * 0.65, SCREEN_WIDTH * 0.3, SCREEN_HEIGHT * 0.1, "ВЫХОД", (180, 40, 40), (220, 60, 60), action=lambda: setattr(self, 'running', False), font=button_font)
        ]


    def create_settings_buttons(self):
        return[
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.38 // 2), SCREEN_HEIGHT * 0.35, SCREEN_WIDTH * 0.38, SCREEN_HEIGHT * 0.1, "Звук", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("voice_settings"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.38 // 2), SCREEN_HEIGHT * 0.49, SCREEN_WIDTH * 0.38, SCREEN_HEIGHT * 0.1, "Видео", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("video_settings"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.38 // 2), SCREEN_HEIGHT * 0.63, SCREEN_WIDTH * 0.38, SCREEN_HEIGHT * 0.1, "Управление", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("clavichi_settings"), sound=self.audio.get_sound(), font=button_font)
        ]


    def create_mode_buttons(self):
        return[
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.4 // 2), SCREEN_HEIGHT * 0.4, SCREEN_WIDTH * 0.4, SCREEN_HEIGHT * 0.1, "ОДИНОЧНЫЙ", (100, 150, 230), (70, 130, 200), action=lambda: self.set_mode("select_game_node"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.4 // 2), SCREEN_HEIGHT * 0.55, SCREEN_WIDTH * 0.4, SCREEN_HEIGHT * 0.1, "МУЛЬТИПЛЕЕР", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("game"), sound=self.audio.get_sound(), font=button_font),
        ]


    def create_select_buttons(self):
        return[
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.38 // 2), SCREEN_HEIGHT * 0.35, SCREEN_WIDTH * 0.38, SCREEN_HEIGHT * 0.1, "Легкий", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("game_ez"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.38 // 2), SCREEN_HEIGHT * 0.49, SCREEN_WIDTH * 0.38, SCREEN_HEIGHT * 0.1, "Нормальный", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("game_norm"), sound=self.audio.get_sound(), font=button_font),
            Button(SCREEN_WIDTH // 2 - (SCREEN_WIDTH * 0.38 // 2), SCREEN_HEIGHT * 0.63, SCREEN_WIDTH * 0.38, SCREEN_HEIGHT * 0.1, "Сложный", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("game_hard"), sound=self.audio.get_sound(), font=button_font)
        ]


    def create_clavichi_buttons(self):
        return [
            Button(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT * 0.35, 200, 50, f"ИГРОК 1 ВВЕРХ: {pg.key.name(self.keys['p1_up']).upper()}", (100, 150, 230), (70, 130, 200), action=lambda: self.start_key_binding("p1_up"), sound=self.audio.get_sound(), font=main_font),
            Button(SCREEN_WIDTH // 2 - 250, SCREEN_HEIGHT * 0.5, 200, 50, f"ИГРОК 1 ВНИЗ: {pg.key.name(self.keys['p1_down']).upper()}", (100, 150, 230), (70, 130, 200), action=lambda: self.start_key_binding("p1_down"), sound=self.audio.get_sound(), font=main_font),
            Button(SCREEN_WIDTH // 2 + 50, SCREEN_HEIGHT * 0.35, 200, 50, f"ИГРОК 2 ВВЕРХ: {pg.key.name(self.keys['p2_up']).upper()}", (0, 200, 100), (0, 230, 130), action=lambda: self.start_key_binding("p2_up"), sound=self.audio.get_sound(), font=main_font),
            Button(SCREEN_WIDTH // 2 + 50, SCREEN_HEIGHT * 0.5, 200, 50, f"ИГРОК 2 ВНИЗ: {pg.key.name(self.keys['p2_down']).upper()}", (0, 200, 100), (0, 230, 130), action=lambda: self.start_key_binding("p2_down"), sound=self.audio.get_sound(), font=main_font)
        ]


    def update_clavichi_buttons(self):  #  пересоздает кнопки после переназначения клавишь
        self.clavichi_buttons = self.create_clavichi_buttons()
        if self.mode == "clavichi_settings":
            self.current_buttons = self.clavichi_buttons


    def update_pochti_all_buttons(self):  # пересоздает кнопки после изменения разрешения экрана
        self.menu_buttons = self.create_menu_buttons()
        self.mode_buttons = self.create_mode_buttons()
        self.settings_buttons = self.create_settings_buttons()
        self.select_buttons = self.create_select_buttons()
        self.select_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("mode_select"), sound=self.audio.get_sound(), font=button_font))


    def update_video_buttons(self):  # ересоздает все кнопки после изменения экрана
        self.update_pochti_all_buttons()
        self.update_voice_buttons()
        self.update_clavichi_buttons()

        self.video_buttons = self.video.creat_vid_buttons(SCREEN_WIDTH, SCREEN_HEIGHT, sound=self.audio.get_sound(), font=main_font)
        self.video_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (150, 150, 150), (120, 120, 120), action=lambda: self.set_mode("settings"), sound=self.audio.get_sound(), font=button_font))
        if self.mode == "video_settings":
            self.current_buttons = self.video_buttons
        elif self.mode == "menu":
            self.current_buttons = self.menu_buttons
        elif self.mode == "settings":
            self.current_buttons = self.settings_buttons
        elif self.mode == "mode_select":
            self.current_buttons = self.mode_buttons
        elif self.mode == "clavichi_settings":
            self.current_buttons = self.clavichi_buttons


    def update_voice_buttons(self):  # пересоздает кнопки после изменения настроек звука
        self.voice_buttons = self.audio.create_buttons(SCREEN_WIDTH, SCREEN_HEIGHT, sound=self.audio.get_sound(), font=main_font)
        self.voice_buttons.append(Button(30, SCREEN_HEIGHT - 70, SCREEN_WIDTH * 0.12, 40, "Назад", (0, 200, 100), (0, 230, 130), action=lambda: self.set_mode("settings"), sound=self.audio.get_sound(), font=button_font))
        if self.mode == "voice_settings":
            self.current_buttons = self.voice_buttons


    def update(self):  # обновляет состояние игры
        if self.mode  in ("game", "game_ez", "game_hard", "game_norm"):
            if self.end_match:
                return

            keys = pg.key.get_pressed()
            if self.left_platform:
                self.left_platform.update(keys[self.keys["p1_up"]], keys[self.keys["p1_down"]])
            if self.mode == "game":
                if self.right_platform:
                    self.right_platform.update(keys[self.keys["p2_up"]], keys[self.keys["p2_down"]])
            elif self.mode == "game_hard":
                if self.right_platform:
                    self.update_bot_smart()
            else:
                if self.right_platform:
                    self.tupoi_bot()
            if self.ball:
                self.ball.update()

                if self.ball.rect.colliderect(self.left_platform.rect):
                    self.ball.speed_x = abs(self.ball.speed_x)
                    self.ball.ball_speed_up_ot_platformi()

                if self.ball.rect.colliderect(self.right_platform.rect):
                    self.ball.speed_x = -abs(self.ball.speed_x)
                    self.ball.ball_speed_up_ot_platformi()

                if self.ball.rect.left < 50:
                    self.cost_2 += 1
                    self.ball.reset(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
                if self.ball.rect.right > SCREEN_WIDTH - 50:
                    self.cost_1 += 1
                    self.ball.reset(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

            time_proshlo = (pg.time.get_ticks() - self.start_time) // 1000
            self.time_left = max(0, self.game_time_match - time_proshlo)

            if not self.end_match:
                if self.time_left <= 0 or self.cost_2 >= 50 or self.cost_1 >= 50:
                    self.end_match_metod()


    def match_start(self, game_mode):  # запускает матчб создает платформы и мячик
        self.game_mode = game_mode
        self.start_match = True
        self.end_match = False
        self.cost_1 = 0
        self.cost_2 = 0
        self.start_time = pg.time.get_ticks()
        self.game_time_match = 300
        self.time_left = self.game_time_match
        self.ball = Ball(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.current_buttons = []


        self.left_platform = Platform(60, SCREEN_HEIGHT // 2, 15, 100, (225, 225, 225))
        self.left_platform.speed = 5
        if game_mode == "mult":
            self.right_platform = Platform(SCREEN_WIDTH - 60, SCREEN_HEIGHT // 2, 15, 100, (225, 225, 225))
            self.right_platform.speed = 5
        elif game_mode == "ez":
            self.right_platform = Platform(SCREEN_WIDTH - 60, SCREEN_HEIGHT // 2, 15, 80, (225, 225, 225))
            self.right_platform.speed = 8
        elif game_mode == "norm":
            self.right_platform = Platform(SCREEN_WIDTH - 60, SCREEN_HEIGHT // 2, 15, 120, (225, 225, 225))
            self.right_platform.speed = 15
        elif game_mode == "hard":
            self.right_platform = Platform(SCREEN_WIDTH - 60, SCREEN_HEIGHT // 2, 15, 125, (225, 225, 225))
            self.right_platform.speed = 6
        self.audio.switch_to_game_music()


    def end_match_metod(self):  # завершает матч и определяет кто выйграл
        self.end_match = True
        self.ishod = 0
        if self.game_mode == "mult":
            if self.cost_1 > self.cost_2:
                self.ishod = 1  # побеждает игрок слева
            elif self.cost_1 < self.cost_2:
                self.ishod = 2  # побеждает игрок справа
            elif self.cost_1 == self.cost_2:
                self.ishod = 3  # ничья
        else:
            if self.cost_1 > self.cost_2:
                self.ishod = 4  # побеждает игрок
            elif self.cost_1 < self.cost_2:
                self.ishod = 5  # побеждает бот
            elif self.cost_1 == self.cost_2:
                self.ishod = 6  # ничья


    def tupoi_bot(self):  # бот который водит платформу вверх и вниз
        self.right_platform.rect.y += self.right_platform.speed * self.bot_napr

        if self.right_platform.rect.top <= 50:
            self.right_platform.rect.top = 50
            self.bot_napr = 1
        elif self.right_platform.rect.bottom >= SCREEN_HEIGHT - 50:
            self.right_platform.rect.bottom = SCREEN_HEIGHT - 50
            self.bot_napr = -1


    def update_bot_smart(self):  # бот который следит за центром мячика и смещает к нему платформу(вверх или вниз)
        if self.ball:
            if self.ball.rect.centery > self.right_platform.rect.centery:
                self.right_platform.rect.y += self.right_platform.speed
            elif self.ball.rect.centery < self.right_platform.rect.centery:
                self.right_platform.rect.y -= self.right_platform.speed

            if self.right_platform.rect.top < 50:
                self.right_platform.rect.top = 50
            if self.right_platform.rect.bottom > SCREEN_HEIGHT - 50:
                self.right_platform.rect.bottom = SCREEN_HEIGHT - 50


    def draw(self):  # отрисовка всего
        self.screen.fill((0, 0, 0))
        if self.mode == "menu":
            title = title_font.render("Ping-Pong", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

        elif self.mode == "mode_select":
            title = title_font.render("ВЫБОР РЕЖИМА", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

            hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint, hint_rect)

        elif self.mode == "settings":
            title = title_font.render("НАСТРОЙКИ", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

            hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint, hint_rect)


        elif self.mode in ("game", "game_ez", "game_norm", "game_hard"):
            self.screen.fill((0, 0, 0))

            pg.draw.rect(self.screen, (225, 225, 225), (50, 50, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 100), 2)  # арена

            if self.right_platform:
                self.screen.blit(self.right_platform.platform, self.right_platform.rect)
            if self.left_platform:
                self.screen.blit(self.left_platform.platform, self.left_platform.rect)
            if self.ball:
                self.screen.blit(self.ball.image, self.ball.rect)

            for y in range(60, SCREEN_HEIGHT - 60, 30):  # еребирает значения от 60 до высоты экрана - 60 px с шагом 30  за каждый круг будет рисоваться маленькая полосочка что в итоге будет выглядеть как пунктирная линия
                pg.draw.rect(self.screen, (225, 225, 225), (SCREEN_WIDTH // 2 - 2, y, 4, 15))  # пунктирная линия проходящая через центр круга

            pg.draw.circle(self.screen, (225, 225, 225), (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), 60, 2)  # круг в центре


            min = self.time_left // 60
            sec = self.time_left % 60

            time_text =  timer_font.render(f"{min}:{sec:02d}", True, (255, 255, 255))  #  таймер
            self.screen.blit(time_text, (SCREEN_WIDTH - 100, 20))

            score_text = title_font.render(f"{self.cost_1}       :       {self.cost_2}", True, (255, 255, 255))


            score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 30))
            self.screen.blit(score_text, score_rect)

            hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint, hint_rect)

            if self.end_match:
                self.screen.fill((0, 0, 0))
                if self.ishod == 1:
                    main_txt = end_match_font.render("ПОБЕЖДАЕТ ИГРОК 1", True, (255, 215, 0))
                    main_rect = main_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
                    self.screen.blit(main_txt, main_rect)
                elif self.ishod == 2:
                    main_txt = end_match_font.render("ПОБЕЖДАЕТ ИГРОК 2", True, (255, 215, 0))
                    main_rect = main_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
                    self.screen.blit(main_txt, main_rect)
                elif self.ishod == 3 or self.ishod == 6:
                    main_txt = end_match_font.render("НИЧЬЯ", True, (255, 255, 255))
                    main_rect = main_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
                    self.screen.blit(main_txt, main_rect)
                elif self.ishod == 4:
                    main_txt = end_match_font.render("ТЫ ВЫЙГРАЛ!", True, (255, 215, 0))
                    main_rect = main_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
                    self.screen.blit(main_txt, main_rect)
                elif self.ishod == 5:
                    main_txt = end_match_font.render("ТЫ ПРОИГРАЛ", True, (255, 80, 80))
                    main_rect = main_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
                    self.screen.blit(main_txt, main_rect)
                score_txt = title_font.render(f"{self.cost_1}       :       {self.cost_2}", True, (255, 255, 255))
                score_rect = score_txt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
                self.screen.blit(score_txt, score_rect)

                hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
                hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
                self.screen.blit(hint, hint_rect)


        elif self.mode == "voice_settings":
            self.screen.fill((0, 0, 0))

            title = title_font.render("Настройки звука", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

            hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint, hint_rect)

        elif self.mode == "video_settings":
            self.screen.fill((0, 0, 0))

            title = title_font.render("Настройки видео", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

            hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint, hint_rect)

        elif self.mode == "select_game_node":
            self.screen.fill((0, 0, 0))
            title = title_font.render("Выберите режим сложности", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

            hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
            self.screen.blit(hint, hint_rect)

        elif self.mode == "clavichi_settings":
            self.screen.fill((0, 0, 0))
            title = title_font.render("Настройки управления", True, (255, 255, 255))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
            self.screen.blit(title, title_rect)

            if self.wait_key:
                hint = main_font.render(self.podskazka, True, (255, 255, 0))
                hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 80))
                self.screen.blit(hint, hint_rect)
            else:
                hint = main_font.render("ESC - выход в меню", True, (150, 150, 150))
                hint_rect = hint.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30))
                self.screen.blit(hint, hint_rect)



        for button in self.current_buttons:  # отрисовка кнопок
            button.draw(self.screen)

        pg.display.flip()


if __name__ == "__main__":
    game = Game()















