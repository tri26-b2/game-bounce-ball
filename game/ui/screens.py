"""GameOverScreen dan WinScreen (PRD §9.7). Milik UI, Audio & Save."""
from __future__ import annotations

import pygame

from game.config import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    COLOR_BG,
    COLOR_BALL,
    COLOR_RING,
    COLOR_TEXT,
)

WARNA_LAPISAN = (0, 0, 0, 160)


def _tulis_tengah(surface, font, teks: str, warna, y: int) -> None:
    """Gambar teks rata tengah secara horizontal pada tinggi y."""
    gambar = font.render(teks, True, warna)
    posisi = gambar.get_rect(center=(SCREEN_WIDTH // 2, y))
    surface.blit(gambar, posisi)


def _gambar_pilihan(surface, font, daftar: list[str], indeks: int, y_awal: int) -> None:
    """Gambar daftar pilihan. Pilihan aktif berwarna COLOR_RING dan diberi tanda '> '."""
    for i, nama in enumerate(daftar):
        if i == indeks:
            teks = "> " + nama
            warna = COLOR_RING
        else:
            teks = nama
            warna = COLOR_TEXT
        _tulis_tengah(surface, font, teks, warna, y_awal + i * 60)


def _gambar_latar(surface) -> None:
    """Gambar latar belakang dengan lapisan gelap transparan agar teks mudah dibaca."""
    surface.fill(COLOR_BG)
    lapisan = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    lapisan.fill(WARNA_LAPISAN)
    surface.blit(lapisan, (0, 0))


class GameOverScreen:
    """Layar Game Over: Ulangi dan Ke Menu."""

    def __init__(self) -> None:
        """Siapkan daftar pilihan, indeks pilihan aktif, dan font."""
        if not pygame.font.get_init():
            pygame.font.init()
        self.pilihan = ["Ulangi", "Ke Menu"]
        self.hasil = ["retry", "menu"]
        self.indeks = 0
        self.font_judul = pygame.font.Font(None, 80)
        self.font_menu = pygame.font.Font(None, 48)
        self.font_kecil = pygame.font.Font(None, 36)

    def handle_event(self, event) -> str | None:
        """Kembalikan "retry", "menu", atau None."""
        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_UP, pygame.K_w):
            self.indeks = (self.indeks - 1) % len(self.pilihan)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.indeks = (self.indeks + 1) % len(self.pilihan)
        elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            hasil = self.hasil[self.indeks]
            self.indeks = 0
            return hasil
        return None

    def draw(self, surface, score: int, high_score: int) -> None:
        """Gambar layar Game Over."""
        _gambar_latar(surface)
        y_judul = SCREEN_HEIGHT // 5
        _tulis_tengah(surface, self.font_judul, "Game Over", COLOR_BALL, y_judul)
        _tulis_tengah(surface, self.font_kecil, f"Skor: {score}", COLOR_TEXT, y_judul + 75)
        _tulis_tengah(
            surface, self.font_kecil, f"High score: {high_score}", COLOR_TEXT, y_judul + 115
        )
        _gambar_pilihan(
            surface, self.font_menu, self.pilihan, self.indeks, SCREEN_HEIGHT * 3 // 5
        )


class WinScreen:
    """Layar Menang."""

    def __init__(self) -> None:
        """Siapkan daftar pilihan, indeks pilihan aktif, dan font."""
        if not pygame.font.get_init():
            pygame.font.init()
        self.pilihan = ["Ke Menu"]
        self.hasil = ["menu"]
        self.indeks = 0
        self.font_judul = pygame.font.Font(None, 80)
        self.font_menu = pygame.font.Font(None, 48)
        self.font_kecil = pygame.font.Font(None, 36)

    def handle_event(self, event) -> str | None:
        """Kembalikan "menu" atau None."""
        if event.type != pygame.KEYDOWN:
            return None

        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            return self.hasil[self.indeks]
        return None

    def draw(self, surface, score: int, high_score: int, new_record: bool) -> None:
        """Gambar layar Menang; tampilkan "Rekor baru!" kalau new_record."""
        _gambar_latar(surface)
        y_judul = SCREEN_HEIGHT // 5
        _tulis_tengah(surface, self.font_judul, "Menang!", COLOR_RING, y_judul)
        _tulis_tengah(surface, self.font_kecil, f"Skor: {score}", COLOR_TEXT, y_judul + 75)
        _tulis_tengah(
            surface, self.font_kecil, f"High score: {high_score}", COLOR_TEXT, y_judul + 115
        )
        if new_record:
            _tulis_tengah(
                surface, self.font_menu, "Rekor baru!", COLOR_RING, y_judul + 170
            )
        _gambar_pilihan(
            surface, self.font_menu, self.pilihan, self.indeks, SCREEN_HEIGHT * 3 // 4
        )