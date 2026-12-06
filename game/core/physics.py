"""Fisika bola: gerak dan tabrakan dengan tile (PRD §9.4). Milik Core & Physics.

Bola digambar sebagai lingkaran, jadi tabrakannya juga dihitung sebagai LINGKARAN,
bukan kotak. Caranya: cari titik di kotak (tile) yang paling dekat dengan pusat bola.
Kalau jarak titik itu ke pusat bola lebih kecil dari jari-jari, berarti bersentuhan.

Kenapa sumbu X dan Y tetap dipisah? Dengan menggerakkan X dulu lalu Y, bola tidak
bergerak terlalu jauh dalam satu langkah, jadi dorongan keluarnya tetap kecil dan stabil.
"""
from __future__ import annotations

import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pygame

    from game.core.ball import Ball
    from game.objects.tile import Tile

# Batas arah dorongan untuk menentukan "lantai", "atap", dan "dinding".
# Arah dorongan (nx, ny) panjangnya 1. ny = -1 artinya bola didorong lurus ke atas (berdiri di lantai).
BATAS_ARAH = 0.5


def _titik_terdekat(cx: float, cy: float, rect: "pygame.Rect") -> tuple[float, float]:
    """Titik di dalam rect yang paling dekat dengan titik (cx, cy)."""
    x = max(rect.left, min(cx, rect.right))
    y = max(rect.top, min(cy, rect.bottom))
    return x, y


def circle_hits_rect(ball: "Ball", rect: "pygame.Rect") -> bool:
    """True kalau lingkaran bola menyentuh rect. Dipakai Game untuk mengecek tabrakan dengan objek."""
    r = ball.rect.width / 2
    cx = ball.x + r
    cy = ball.y + r
    x, y = _titik_terdekat(cx, cy, rect)
    dx = cx - x
    dy = cy - y
    return dx * dx + dy * dy < r * r


def _dorong_keluar(ball: "Ball", tiles: list["Tile"]) -> None:
    """Dorong lingkaran bola keluar dari setiap tile yang ditembus, lalu atur kecepatannya."""
    r = ball.rect.width / 2
    for tile in tiles:
        cx = ball.x + r
        cy = ball.y + r
        x, y = _titik_terdekat(cx, cy, tile.rect)
        dx = cx - x
        dy = cy - y
        jarak_kuadrat = dx * dx + dy * dy
        if jarak_kuadrat >= r * r:
            continue  # tidak bersentuhan

        if jarak_kuadrat == 0:
            # Pusat bola sudah masuk ke dalam tile (jarang terjadi): dorong lurus ke atas.
            nx, ny = 0.0, -1.0
            tembus = cy - tile.rect.top + r
        else:
            jarak = math.sqrt(jarak_kuadrat)
            nx = dx / jarak          # arah dorongan, dari tile ke pusat bola
            ny = dy / jarak
            tembus = r - jarak       # seberapa dalam bola masuk ke tile

        ball.x = ball.x + nx * tembus
        ball.y = ball.y + ny * tembus

        # Hapus hanya bagian kecepatan yang mengarah ke dalam tile.
        # Di lantai datar (ny = -1) ini sama dengan vy = 0; di atap (ny = 1) juga vy = 0;
        # di dinding (nx = +-1) vx = 0. Di pojok (arah miring), bagian yang menyusur
        # permukaan tetap ada, jadi bola menggelinding jatuh dari ujung bata.
        menuju_tile = ball.vx * nx + ball.vy * ny
        if menuju_tile < 0:
            ball.vx = ball.vx - menuju_tile * nx
            ball.vy = ball.vy - menuju_tile * ny

        if ny < -BATAS_ARAH:
            ball.on_ground = True        # didorong ke atas = berdiri di lantai


def _menyentuh_lantai(ball: "Ball", tiles: list["Tile"]) -> bool:
    """Cek kaki: apakah ada tile tepat di bawah bola (1 piksel) yang bisa dipijak."""
    r = ball.rect.width / 2
    cx = ball.x + r
    cy = ball.y + r + 1
    for tile in tiles:
        x, y = _titik_terdekat(cx, cy, tile.rect)
        dx = cx - x
        dy = cy - y
        jarak_kuadrat = dx * dx + dy * dy
        if 0 < jarak_kuadrat < r * r and dy / math.sqrt(jarak_kuadrat) < -BATAS_ARAH:
            return True
    return False


def move_and_collide(ball: "Ball", tiles: list["Tile"], dt: float) -> None:
    """Gerakkan bola sumbu X dulu lalu sumbu Y, dorong keluar dari tile yang ditabrak,
    dan atur ball.on_ground. Menabrak atap -> vy = 0."""
    ball.on_ground = False

    # 1. Sumbu X (kiri-kanan)
    ball.x = ball.x + ball.vx * dt
    _dorong_keluar(ball, tiles)

    # 2. Sumbu Y (atas-bawah)
    ball.y = ball.y + ball.vy * dt
    _dorong_keluar(ball, tiles)

    # 3. Cek kaki: saat diam di lantai, gerakan per frame bisa sangat kecil sehingga
    #    bola tidak sempat menembus tile. Kita cek 1 piksel di bawah bola.
    if not ball.on_ground and ball.vy >= 0:
        ball.on_ground = _menyentuh_lantai(ball, tiles)

    ball.sync_rect()
