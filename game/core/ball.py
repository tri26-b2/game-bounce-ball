"""Class Ball, bola pemain (PRD §9.3). Milik Core & Physics."""
from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.config import (
    COLOR_BALL,
    GRAVITY,
    JUMP_BOOST,
    JUMP_SPEED,
    MAX_FALL_SPEED,
    MOVE_SPEED,
    POWERUP_DURATION,
    RING_SCORE,
    START_LIVES,
)
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.level.camera import Camera


class Ball(GameObject):
    """Bola yang dikendalikan pemain.

    Nyawa, skor, dan cincin hanya boleh diubah lewat method di class ini
    (enkapsulasi). Objek lain cukup memanggil take_damage(), collect_ring(), dst.
    """

    color = COLOR_BALL
    image_name = "ball"

    def __init__(self, x: float, y: float) -> None:
        """Buat bola di posisi (x, y) dengan nyawa awal START_LIVES."""
        super().__init__(x, y)
        # Posisi presisi (float). rect hanya bisa menyimpan bilangan bulat,
        # jadi posisi asli disimpan di sini lalu disalin ke rect.
        self.x = float(x)
        self.y = float(y)
        self.vx = 0.0
        self.vy = 0.0
        self.on_ground = False
        self.lives = START_LIVES
        self.score = 0
        self.rings_collected = 0
        self.spawn_point = (float(x), float(y))
        self.reached_exit = False
        self.jump_boost_timer = 0.0
        self.events = []  # daftar kejadian untuk suara, dibaca lewat pop_events()
        # True kalau tombol lompat sudah ditekan di frame sebelumnya. Dipakai supaya
        # satu kali tekan = satu kali lompat (tombol harus dilepas dulu untuk lompat lagi).
        self.jump_held = False

    @property
    def is_dead(self) -> bool:
        """True kalau nyawa sudah habis."""
        return self.lives <= 0

    def sync_rect(self) -> None:
        """Salin posisi presisi (x, y) ke rect."""
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

    def handle_input(self, keys) -> None:
        """Baca tombol yang sedang ditekan: kiri/kanan mengatur vx, lompat memanggil jump().

        jump() hanya dipanggil saat tombol lompat BARU ditekan. Kalau tombol ditahan,
        bola tidak melompat terus-menerus. Ini mencegah suara "jump" berbunyi setiap
        frame saat kepala bola menempel di atap (misalnya di celah setinggi 1 tile).
        """
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -MOVE_SPEED
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = MOVE_SPEED
        else:
            self.vx = 0

        lompat_ditekan = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
        if lompat_ditekan and not self.jump_held:
            self.jump()
        self.jump_held = lompat_ditekan

    def jump(self) -> None:
        """Lompat, hanya kalau bola sedang di lantai.

        Sumbu Y Pygame menghadap ke bawah, jadi kecepatan ke atas bernilai negatif.
        """
        if not self.on_ground:
            return

        speed = JUMP_SPEED
        if self.jump_boost_timer > 0:
            speed = speed * JUMP_BOOST
        self.vy = -speed
        self.on_ground = False
        self.emit("jump")

    def update(self, dt: float) -> None:
        """Tambah gravitasi ke vy dan kurangi waktu power-up.

        Posisi TIDAK dipindahkan di sini; itu tugas move_and_collide().
        """
        self.vy = self.vy + GRAVITY * dt
        if self.vy > MAX_FALL_SPEED:
            self.vy = MAX_FALL_SPEED

        if self.jump_boost_timer > 0:
            self.jump_boost_timer = self.jump_boost_timer - dt
            if self.jump_boost_timer < 0:
                self.jump_boost_timer = 0

    def take_damage(self) -> None:
        """Kurangi nyawa 1 kalau belum mati. Kalau masih hidup, muncul lagi di spawn_point."""
        if self.is_dead:
            return

        self.lives = self.lives - 1
        if not self.is_dead:
            self.respawn()
        self.emit("hurt")

    def respawn(self) -> None:
        """Pindah ke spawn_point dan berhenti bergerak."""
        self.x, self.y = self.spawn_point
        self.vx = 0
        self.vy = 0
        self.on_ground = False
        self.sync_rect()

    def set_checkpoint(self, x: float, y: float) -> None:
        """Jadikan (x, y) tempat muncul berikutnya."""
        self.spawn_point = (float(x), float(y))
        self.emit("checkpoint")

    def collect_ring(self) -> None:
        """Tambah jumlah cincin dan skor."""
        self.rings_collected = self.rings_collected + 1
        self.add_score(RING_SCORE)
        self.emit("ring")

    def add_score(self, points: int) -> None:
        """Tambah skor sebanyak points."""
        self.score = self.score + points

    def add_life(self) -> None:
        """Tambah nyawa 1."""
        self.lives = self.lives + 1

    def apply_powerup(self, kind: str) -> None:
        """Terapkan power-up: "jump" = lompat tinggi sementara, "life" = nyawa +1."""
        if kind == "jump":
            self.jump_boost_timer = POWERUP_DURATION
        elif kind == "life":
            self.add_life()
        self.emit("powerup")

    def reset_for_level(self, start: tuple[float, float]) -> None:
        """Siapkan bola untuk level baru. Nyawa dan skor TIDAK direset."""
        self.x = float(start[0])
        self.y = float(start[1])
        self.spawn_point = (self.x, self.y)
        self.rings_collected = 0
        self.reached_exit = False
        self.vx = 0
        self.vy = 0
        self.jump_boost_timer = 0
        self.on_ground = False
        self.sync_rect()

    def emit(self, event_name: str) -> None:
        """Simpan nama kejadian (untuk suara)."""
        self.events.append(event_name)

    def pop_events(self) -> list[str]:
        """Kembalikan semua kejadian lalu kosongkan daftarnya."""
        events = self.events
        self.events = []
        return events

    def draw(self, surface: pygame.Surface, camera: "Camera") -> None:
        """Gambar bola. Kalau gambar belum ada, pakai lingkaran merah (bukan kotak)."""
        if self.image is not None:
            super().draw(surface, camera)
            return

        screen_rect = camera.apply(self.rect)
        pygame.draw.circle(surface, self.color, screen_rect.center, self.rect.width // 2)
