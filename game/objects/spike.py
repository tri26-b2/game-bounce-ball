"""Class Spike (PRD §9.5). Milik Objek & Rintangan.

Gambar duri hanya mengisi bagian bawah petak (tiga segitiga dari y = 14 px sampai bawah).
Supaya bola tidak mati sebelum menyentuh gambarnya, Spike punya hitbox yang lebih kecil
dari rect-nya: kotak di bagian bawah petak, tempat segitiga duri berada.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

import pygame

from game.config import COLOR_SPIKE, TILE_SIZE
from game.core.physics import circle_hits_rect
from game.core.game_object import GameObject

if TYPE_CHECKING:
    from game.core.ball import Ball


# Ukuran hitbox duri, dihitung dari ukuran petak supaya tetap pas kalau TILE_SIZE berubah.
# Bagian atas petak (sekitar 3/8 tinggi) kosong di gambar, jadi tidak ikut dihitung.
JARAK_SAMPING = TILE_SIZE // 16          # 3 px di kiri dan kanan
JARAK_ATAS = TILE_SIZE * 3 // 8          # 18 px kosong di atas


class Spike(GameObject):
    """Duri (simbol ^)."""

    color = COLOR_SPIKE
    image_name = "spike"

    def __init__(self, x: float, y: float) -> None:
        """Buat Spike di posisi (x, y)."""
        super().__init__(x, y)

    def hitbox(self) -> pygame.Rect:
        """Kotak tempat duri benar-benar berada (bagian bawah petak)."""
        return pygame.Rect(
            self.rect.x + JARAK_SAMPING,
            self.rect.y + JARAK_ATAS,
            self.rect.width - 2 * JARAK_SAMPING,
            self.rect.height - JARAK_ATAS,
        )

    def on_collide(self, ball: "Ball") -> None:
        """Kurangi nyawa bola lewat Ball.take_damage(), tapi hanya kalau bola menyentuh durinya.

        Game memanggil method ini saat bola menyentuh rect petak duri (48x48). Di sini dicek
        lagi apakah lingkaran bola benar-benar menyentuh hitbox duri yang lebih kecil.
        """
        if circle_hits_rect(ball, self.hitbox()):
            ball.take_damage()
