"""Class Game untuk game loop dan perpindahan state sesuai PRD §9.8.

Mengatur menu, permainan, pause, Game Over, Menang, penyimpanan skor, serta suara dan musik.
"""

from __future__ import annotations

import pygame

from game.config import COLOR_BG, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, TITLE
from game.core.assets import load_image
from game.core.ball import Ball
from game.core.physics import circle_hits_rect, move_and_collide
from game.level import Camera, Level, get_level_files
from game.ui import (
    AudioManager,
    GameOverScreen,
    HUD,
    MainMenu,
    PauseMenu,
    SaveManager,
    WinScreen,
)


class Game:
    """Mengatur game loop, state, level, UI, penyimpanan skor, serta suara dan musik."""

    def __init__(self) -> None:
        """Inisialisasi pygame, layar, UI, suara, penyimpanan, dan state awal."""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True

        self.main_menu = MainMenu()
        self.pause_menu = PauseMenu()
        self.hud = HUD()
        self.game_over_screen = GameOverScreen()
        self.win_screen = WinScreen()
        self.save = SaveManager()
        # AudioManager aman walaupun file suara tidak ada atau mixer gagal: semua method diam saja.
        self.audio = AudioManager()

        self.background = load_image("background", (SCREEN_WIDTH, SCREEN_HEIGHT))

        self.level_files = get_level_files()
        self.level_index = 0
        self.level = None
        self.camera = None
        self.ball = None
        self.new_record = False
        self.state = "menu"

    def new_game(self) -> None:
        """Mulai permainan baru dari level pertama, lalu putar musik latar."""
        self.load_level(0)
        start_x, start_y = self.level.ball_start
        self.ball = Ball(start_x, start_y)
        self.new_record = False
        # Tabel suara PRD §9.8: permainan baru (dari "Mulai" atau "Ulangi") -> musik diputar.
        self.audio.play_music()

    def load_level(self, index: int) -> None:
        """Muat level berdasarkan indeks dan buat kameranya."""
        self.level_index = index
        self.level = Level(self.level_files[index])
        self.camera = Camera(self.level.width, self.level.height)

    def next_level(self) -> None:
        """Muat level berikutnya, atau simpan skor sebelum state Menang."""
        # Setiap level selesai -> suara pintu keluar (PRD §9.8 langkah 11).
        self.audio.play_sound("exit")

        if self.level_index + 1 < len(self.level_files):
            self.load_level(self.level_index + 1)
            self.ball.reset_for_level(self.level.ball_start)
            return

        self.new_record = self.save.update_high_score(self.ball.score)
        # Masuk "win": hentikan musik, lalu putar suara menang.
        self.audio.stop_music()
        self.audio.play_sound("win")
        self.state = "win"

    def run(self) -> None:
        """Jalankan loop utama sampai game dihentikan."""
        while self.running:
            dt = self.clock.tick(FPS) / 1000
            dt = min(dt, 3 / FPS)

            self.handle_events()
            if self.running and self.state == "playing":
                self.update(dt)
            self.draw()

        pygame.quit()

    def handle_events(self) -> None:
        """Teruskan event ke UI sesuai state dan atur perpindahan state."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                continue

            if self.state == "playing":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    self.state = "paused"
                continue

            if self.state == "menu":
                result = self.main_menu.handle_event(event)
                if result == "start":
                    self.new_game()
                    self.state = "playing"
                elif result == "quit":
                    self.running = False

            elif self.state == "paused":
                result = self.pause_menu.handle_event(event)
                if result == "resume":
                    self.state = "playing"
                elif result == "menu":
                    # Dari pause kembali ke menu: musik dihentikan. Pause sendiri tidak menghentikan musik.
                    self.audio.stop_music()
                    self.state = "menu"

            elif self.state == "game_over":
                result = self.game_over_screen.handle_event(event)
                if result == "retry":
                    self.new_game()
                    self.state = "playing"
                elif result == "menu":
                    self.state = "menu"

            elif self.state == "win":
                result = self.win_screen.handle_event(event)
                if result == "menu":
                    self.state = "menu"

    def update(self, dt: float) -> None:
        """Perbarui satu frame permainan mengikuti urutan PRD §9.8."""
        ball = self.ball
        level = self.level

        ball.handle_input(pygame.key.get_pressed())
        ball.update(dt)
        move_and_collide(ball, level.tiles, dt)
        level.update(dt)

        ball.reached_exit = False

        for game_object in level.objects:
            # Tabrakan dihitung dengan lingkaran bola, bukan kotaknya, supaya sesuai gambar.
            if game_object.active and circle_hits_rect(ball, game_object.rect):
                game_object.on_collide(ball)
                if ball.is_dead:
                    break

        if ball.rect.top > level.height:
            ball.take_damage()

        # 9. Putar suara untuk setiap kejadian bola (jump, hurt, ring, checkpoint, powerup).
        #    pop_events() dipanggil sekali per frame supaya setiap suara hanya diputar sekali.
        for event_name in ball.pop_events():
            self.audio.play_sound(event_name)

        self.camera.update(ball.rect)

        if ball.is_dead:
            self.save.update_high_score(ball.score)
            # Masuk "game_over": hentikan musik, lalu putar suara kalah.
            self.audio.stop_music()
            self.audio.play_sound("game_over")
            self.state = "game_over"
        elif level.is_complete(ball):
            self.next_level()

    def draw(self) -> None:
        """Gambar tampilan sesuai state game."""
        self.screen.fill(COLOR_BG)

        if self.state == "menu":
            self.main_menu.draw(self.screen, self.save.get_high_score())

        elif self.state in ("playing", "paused"):
            if self.background is not None:
                self.screen.blit(self.background, (0, 0))

            self.level.draw(self.screen, self.camera)
            self.ball.draw(self.screen, self.camera)
            self.hud.draw(
                self.screen,
                self.ball,
                self.level_index + 1,
                self.level.total_rings,
            )

            if self.state == "paused":
                self.pause_menu.draw(self.screen)

        elif self.state == "game_over":
            self.game_over_screen.draw(
                self.screen,
                self.ball.score,
                self.save.get_high_score(),
            )

        elif self.state == "win":
            self.win_screen.draw(
                self.screen,
                self.ball.score,
                self.save.get_high_score(),
                self.new_record,
            )

        pygame.display.flip()