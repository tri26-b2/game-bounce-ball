"""HUD (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

from typing import TYPE_CHECKING
import pygame

from game.config import COLOR_TEXT

if TYPE_CHECKING:
    from game.core.ball import Ball


class HUD:
    """Menampilkan nyawa, skor, cincin, dan nomor level. Hanya membaca data bola."""

    def __init__(self) -> None:
        """Menyiapkan font untuk teks HUD."""
        if not pygame.font.get_init():
            pygame.font.init()
        self.font = pygame.font.Font(None, 28)

    def draw(self, surface, ball: "Ball", level_number: int, total_rings: int) -> None:
        """Gambar HUD beserta kotak gelap transparan di pojok kiri atas layar."""
        teks = (
            f"Level {level_number}   "
            f"Nyawa {ball.lives}   "
            f"Skor {ball.score}   "
            f"Cincin {ball.rings_collected}/{total_rings}"
        )
        permukaan_teks = self.font.render(teks, True, COLOR_TEXT)

        # Ukuran jarak tepi dan posisi kotak di pojok kiri atas
        padding_x = 12
        padding_y = 8
        posisi_x = 10
        posisi_y = 10

        lebar_kotak = permukaan_teks.get_width() + padding_x * 2
        tinggi_kotak = permukaan_teks.get_height() + padding_y * 2

        # Buat kotak hitam transparan supaya tulisan putih tetap terbaca jelas
        kotak_latar = pygame.Surface((lebar_kotak, tinggi_kotak), pygame.SRCALPHA)
        kotak_latar.fill((0, 0, 0, 150))

        surface.blit(kotak_latar, (posisi_x, posisi_y))
        surface.blit(permukaan_teks, (posisi_x + padding_x, posisi_y + padding_y))