"""Fisika bola: gerak dan tabrakan dengan tile (PRD §9.4). Milik Core & Physics.

Bola digambar sebagai lingkaran, jadi tabrakannya juga dihitung sebagai LINGKARAN,
bukan kotak. Caranya: cari titik di kotak (tile) yang paling dekat dengan pusat bola.
Kalau jarak titik itu ke pusat bola lebih kecil dari jari-jari, berarti bersentuhan.

Bola digerakkan sumbu X dulu, lalu sumbu Y:
- Sumbu X: bola hanya didorong lurus ke samping. Tembok yang tersusun dari beberapa
  tile tidak mengerem lompatan, walaupun ada sambungan antar-tile.
- Sumbu Y: lantai dan atap datar diproses dulu. Pojok di bawah bola membuat bola
  menggelinding jatuh dari ujung tile. Pojok di atas bola menggeser bola ke samping
  supaya lompatan tidak terpotong.
"""
from __future__ import annotations

import math
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pygame

    from game.core.ball import Ball
    from game.objects.tile import Tile

# Batas arah dorongan untuk menentukan "lantai". Arah dorongan (nx, ny) panjangnya 1;
# ny = -1 artinya bola didorong lurus ke atas (berdiri di lantai datar).
BATAS_ARAH = 0.5


def _jari_jari(ball: "Ball") -> float:
    """Jari-jari bola (setengah lebar rect)."""
    return ball.rect.width / 2


def _titik_terdekat(cx: float, cy: float, rect: "pygame.Rect") -> tuple[float, float]:
    """Titik di dalam rect yang paling dekat dengan titik (cx, cy)."""
    x = max(rect.left, min(cx, rect.right))
    y = max(rect.top, min(cy, rect.bottom))
    return x, y


def _bersentuhan(ball: "Ball", rect: "pygame.Rect") -> bool:
    """True kalau lingkaran bola menembus rect (bukan hanya menempel di tepinya)."""
    r = _jari_jari(ball)
    cx = ball.x + r
    cy = ball.y + r
    x, y = _titik_terdekat(cx, cy, rect)
    dx = cx - x
    dy = cy - y
    return dx * dx + dy * dy < r * r


def circle_hits_rect(ball: "Ball", rect: "pygame.Rect") -> bool:
    """True kalau lingkaran bola menyentuh rect. Dipakai Game untuk mengecek tabrakan dengan objek."""
    return _bersentuhan(ball, rect)


def _dorong_ke_samping(ball: "Ball", rect: "pygame.Rect") -> None:
    """Geser bola lurus ke samping sampai lingkarannya tidak menembus rect lagi."""
    r = _jari_jari(ball)
    cx = ball.x + r
    cy = ball.y + r
    # Jarak tegak pusat bola ke rect (0 kalau pusat sejajar dengan sisi rect).
    _, y = _titik_terdekat(cx, cy, rect)
    dy = cy - y
    lebar = math.sqrt(max(0.0, r * r - dy * dy))   # jarak mendatar minimal agar tidak menembus
    if cx < rect.centerx:
        ball.x = rect.left - lebar - r
        if ball.vx > 0:
            ball.vx = 0                  # menabrak dinding di kanan
    else:
        ball.x = rect.right + lebar - r
        if ball.vx < 0:
            ball.vx = 0                  # menabrak dinding di kiri


def _gerak_x(ball: "Ball", tiles: list["Tile"]) -> None:
    """Sumbu X: dorong bola lurus ke samping dari tile yang ditabrak."""
    r = _jari_jari(ball)
    for tile in tiles:
        if not _bersentuhan(ball, tile.rect):
            continue
        cx = ball.x + r
        if tile.rect.left <= cx <= tile.rect.right:
            continue                     # bola di atas/bawah tile: diurus sumbu Y
        _dorong_ke_samping(ball, tile.rect)


def _gerak_y(ball: "Ball", tiles: list["Tile"]) -> None:
    """Sumbu Y: lantai/atap datar dulu, lalu pojok."""
    r = _jari_jari(ball)

    # 1. Lantai dan atap datar: pusat bola berada di atas atau di bawah tile.
    for tile in tiles:
        cx = ball.x + r
        if not (tile.rect.left <= cx <= tile.rect.right):
            continue
        if not _bersentuhan(ball, tile.rect):
            continue
        cy = ball.y + r
        if cy < tile.rect.centery:
            ball.y = tile.rect.top - 2 * r          # berdiri di lantai
            ball.on_ground = True
            if ball.vy > 0:
                ball.vy = 0
        else:
            ball.y = tile.rect.bottom               # kepala menabrak atap
            if ball.vy < 0:
                ball.vy = 0

    # 2. Pojok: tile yang masih tertembus setelah langkah 1.
    for tile in tiles:
        if not _bersentuhan(ball, tile.rect):
            continue
        cx = ball.x + r
        cy = ball.y + r
        x, y = _titik_terdekat(cx, cy, tile.rect)
        if y < cy:
            # Pojok ada di atas bola: geser ke samping supaya lompatan tidak terpotong.
            _dorong_ke_samping(ball, tile.rect)
            continue

        # Pojok ada di bawah bola: dorong keluar searah dari pojok ke pusat bola,
        # sehingga bola menggelinding jatuh dari ujung tile.
        dx = cx - x
        dy = cy - y
        jarak = math.sqrt(dx * dx + dy * dy)
        if jarak == 0:
            ball.y = tile.rect.top - 2 * r
            continue
        nx = dx / jarak
        ny = dy / jarak
        tembus = r - jarak
        ball.x = ball.x + nx * tembus
        ball.y = ball.y + ny * tembus
        # Hapus hanya bagian kecepatan yang menuju pojok; sisanya membuat bola menggelinding.
        menuju_tile = ball.vx * nx + ball.vy * ny
        if menuju_tile < 0:
            ball.vx = ball.vx - menuju_tile * nx
            ball.vy = ball.vy - menuju_tile * ny
        if ny < -BATAS_ARAH:
            ball.on_ground = True


def _menyentuh_lantai(ball: "Ball", tiles: list["Tile"]) -> bool:
    """Cek kaki: apakah ada tile tepat di bawah bola (1 piksel) yang bisa dipijak."""
    r = _jari_jari(ball)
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
    _gerak_x(ball, tiles)

    # 2. Sumbu Y (atas-bawah)
    ball.y = ball.y + ball.vy * dt
    _gerak_y(ball, tiles)

    # 3. Cek kaki: saat diam di lantai, gerakan per frame bisa sangat kecil sehingga
    #    bola tidak sempat menembus tile. Kita cek 1 piksel di bawah bola.
    if not ball.on_ground and ball.vy >= 0:
        ball.on_ground = _menyentuh_lantai(ball, tiles)

    ball.sync_rect()
