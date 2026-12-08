# PRD — Game Bounce Ball

> **Dokumen ini adalah sumber kebenaran proyek.**
> Kalau ada yang bertentangan dengan PRD (chat grup, saran AI, atau dokumen lain), yang berlaku adalah PRD.
> PRD hanya boleh diubah oleh **Koordinator**, lewat Pull Request yang diumumkan ke semua kelompok.

---

## 1. Ringkasan

Game platformer 2D ala *Bounce* (game bola merah di HP Nokia). Pemain mengendalikan bola yang bisa bergerak dan melompat. Di setiap level, pemain harus mengumpulkan **semua cincin**, menghindari duri dan musuh, lalu masuk ke **pintu keluar**.

Dibuat dengan **Python + Pygame** oleh 25 mahasiswa yang dibagi menjadi 7 kelompok. Fokus penilaian: **konsep OOP (class)**, kerja tim, dan game yang bisa dimainkan dari awal sampai tamat.

## 2. Tujuan

1. Game bisa dimainkan dari menu utama sampai layar menang tanpa crash.
2. Konsep OOP terlihat jelas:

| Konsep | Contoh di proyek ini |
|---|---|
| Class & object | `Ball`, `Level`, `Camera`, `HUD`, dan lain-lain |
| Inheritance | Semua objek game turunan `GameObject`; `FlyingEnemy` turunan `Enemy` |
| Polymorphism | Setiap objek punya `on_collide(ball)` dengan efek berbeda, dipanggil dengan cara yang sama |
| Encapsulation | Nyawa dan skor bola hanya diubah lewat method `Ball` (`take_damage()`, `add_score()`, dst.) |
| Composition | `Game` berisi `Level`, `Camera`, `HUD`; `Level` berisi banyak `GameObject` |

3. Setiap anggota punya kontribusi yang jelas dan bisa menjelaskan kodenya.
4. Kode rapi, mengikuti kontrak, dan punya unit test.

## 3. Di luar cakupan (JANGAN dikerjakan)

Hal-hal berikut **tidak boleh** dikerjakan, walaupun terlihat keren atau disarankan AI:

- Multiplayer atau fitur online/jaringan.
- Library selain `pygame` dan `pytest` (tidak ada numpy, pymunk, arcade, dan lain-lain). Pengecualian: `PyInstaller` boleh dipakai **hanya** di workflow rilis (§12), untuk membungkus game menjadi `.exe`; tidak boleh di-import di kode game.
- Grafis 3D, shader, atau engine lain.
- Login, akun, database, atau server.
- Menulis ulang (*rewrite*) kode kelompok lain.
- Mengubah kontrak class (§9) tanpa persetujuan Koordinator.
- Fitur cadangan (§6) sebelum **semua** fitur wajib selesai dan disetujui Koordinator.

## 4. Teknologi

| Hal | Pilihan |
|---|---|
| Bahasa | Python 3.10 atau lebih baru |
| Library game | `pygame` 2.6 |
| Testing | `pytest` |
| Kolaborasi | GitHub (Issues, Pull Request, branch) |
| Format peta level | File teks `.txt` |
| Simpan data | File `save.json` |
| Build rilis | `PyInstaller`, dijalankan otomatis oleh GitHub Actions (`.github/workflows/rilis-exe.yml`) |

`requirements.txt`:

```
pygame==2.6.1
pytest==8.3.3
```

## 5. Gameplay

**Kontrol**

| Tombol | Aksi |
|---|---|
| ← / → atau A / D | Gerak kiri / kanan |
| Spasi, ↑, atau W | Lompat (hanya saat bola menyentuh lantai) |
| Esc | Pause; saat pause, Esc lagi = Lanjut |
| Enter | Pilih di menu |

**Aturan**

- Bola mulai dengan **3 nyawa**.
- Kena **duri** atau **musuh**: nyawa berkurang 1, lalu bola muncul lagi di **checkpoint terakhir** (atau posisi awal level kalau belum ada checkpoint).
- Jatuh ke bawah peta (lewat lubang di baris paling bawah, §10): sama seperti kena duri.
- Nyawa habis: **Game Over**.
- Di layar Game Over, **Ulangi** memulai permainan baru dari **level 1** dengan **3 nyawa dan skor 0**.
- Ambil **cincin**: skor +100.
- **Pintu keluar** hanya menyelesaikan level kalau **semua cincin di level itu sudah diambil**. Kalau cincin belum lengkap, menyentuh pintu tidak berpengaruh apa-apa: pemain harus kembali ke pintu setelah semua cincin terkumpul.
- Power-up **lompat tinggi** (`J`): kekuatan lompat ×1.4 selama 5 detik.
- Power-up **nyawa** (`L`): nyawa +1.
- Semua level selesai: layar **Menang**.
- **High score** disimpan ke `save.json` dan ditampilkan di menu utama.

## 6. Fitur

### Wajib (harus ada sebelum rilis)

1. Bola bergerak dan melompat dengan gravitasi.
2. Tabrakan dengan tile (lantai/dinding/atap).
3. Objek: Tile, Spike, Ring, Checkpoint, Enemy, FlyingEnemy, PowerUp, ExitDoor.
4. Peta level dibaca dari file `.txt`, minimal **5 level**.
5. Kamera mengikuti bola (*side-scrolling*).
6. Menu utama, pause, HUD (nyawa, skor, cincin, nomor level), layar Game Over, layar Menang.
7. Simpan dan tampilkan high score.
8. Suara minimal untuk: lompat, ambil cincin, kena damage.
9. Unit test untuk logika penting (Ball, tabrakan, Level, SaveManager).
10. Diagram UML class dan README.

### Cadangan (hanya setelah semua fitur wajib selesai **dan** disetujui Koordinator)

- Level tambahan (level 6 sampai 10).
- Mode *time attack*.
- Animasi sprite dan efek partikel.
- Level editor sederhana.

## 7. Struktur folder & kepemilikan

```
game-bounce-ball/
├── main.py                      # Koordinator
├── requirements.txt             # Koordinator
├── README.md                    # Aset & Dokumen
├── AGENTS.md                    # Koordinator (aturan untuk AI)
├── CLAUDE.md                    # Koordinator (aturan untuk Claude Code)
├── .cursor/                     # Koordinator (aturan untuk Cursor)
├── .github/                     # Koordinator (template Issue/PR, instruksi Copilot)
├── docs/
│   ├── PRD.md                   # Koordinator
│   ├── UML.md                   # Aset & Dokumen
│   ├── tim/                     # Koordinator (instruksi tiap kelompok)
│   └── laporan/                 # Aset & Dokumen
├── assets/                      # Aset & Dokumen
│   ├── CREDITS.md               # sumber dan lisensi aset
│   ├── images/
│   └── sounds/
├── game/
│   ├── __init__.py              # Koordinator
│   ├── config.py                # Core & Physics
│   ├── game.py                  # Core & Physics
│   ├── core/                    # Core & Physics
│   │   ├── __init__.py
│   │   ├── assets.py
│   │   ├── game_object.py
│   │   ├── ball.py
│   │   └── physics.py
│   ├── objects/                 # Objek & Rintangan
│   │   ├── __init__.py
│   │   ├── tile.py
│   │   ├── spike.py
│   │   ├── ring.py
│   │   ├── checkpoint.py
│   │   ├── enemy.py             # Enemy dan FlyingEnemy
│   │   ├── powerup.py
│   │   └── exit_door.py
│   ├── level/                   # Level & Kamera
│   │   ├── __init__.py
│   │   ├── level.py
│   │   ├── camera.py
│   │   └── maps/
│   │       ├── level_01.txt
│   │       └── ...
│   └── ui/                      # UI, Audio & Save
│       ├── __init__.py
│       ├── menu.py              # MainMenu, PauseMenu
│       ├── hud.py
│       ├── screens.py           # GameOverScreen, WinScreen
│       ├── audio.py
│       └── save_manager.py
└── tests/                       # QA & Testing
    ├── conftest.py
    ├── TEST_CASES.md
    └── test_*.py
```

Selain itu, setiap folder kelompok (`assets/`, `docs/`, `game/core/`, `game/objects/`, `game/level/`, `game/ui/`, `tests/`) berisi `AGENTS.md` dan `CLAUDE.md`, yaitu aturan AI untuk folder itu. File ini **milik Koordinator**, bukan milik kelompok pemilik folder.

| Kelompok | Jumlah | Boleh mengubah |
|---|---|---|
| 1 · Koordinator | 1 | `main.py`, `requirements.txt`, `AGENTS.md`, `CLAUDE.md`, `.github/`, `.cursor/`, `game/__init__.py`, `docs/PRD.md`, `docs/tim/`, `AGENTS.md` dan `CLAUDE.md` di semua folder |
| 2 · Aset & Dokumen | 3 | `assets/` (termasuk `CREDITS.md`), `docs/UML.md`, `docs/laporan/`, `README.md` |
| 3 · Core & Physics | 4 | `game/config.py`, `game/game.py`, `game/core/` |
| 4a · Objek & Rintangan | 4 | `game/objects/` |
| 4b · Level & Kamera | 4 | `game/level/` |
| 5 · UI, Audio & Save | 4 | `game/ui/` |
| 6 · QA & Testing | 5 | `tests/` |

**Aturan:** setiap kelompok **hanya** mengubah file miliknya. Butuh perubahan di file kelompok lain? Buat **GitHub Issue** dengan label kelompok tersebut.

## 8. Konstanta (`game/config.py`)

Semua angka penting diambil dari sini. **Dilarang menulis angka ini langsung (*hardcode*) di file lain.**

```python
# Layar
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 540
FPS = 60
TITLE = "Bounce Ball"

# Ukuran satu petak peta (piksel)
TILE_SIZE = 48

# Fisika (satuan: piksel per detik, dt dalam detik)
GRAVITY = 1800
MOVE_SPEED = 240
JUMP_SPEED = 720
MAX_FALL_SPEED = 900
JUMP_BOOST = 1.4
POWERUP_DURATION = 5.0

# Musuh
ENEMY_SPEED = 80
ENEMY_DISTANCE = TILE_SIZE * 3

# Aturan
START_LIVES = 3
RING_SCORE = 100

# Path
ASSET_DIR = "assets"
SAVE_FILE = "save.json"

# Warna cadangan (dipakai kalau gambar belum ada)
COLOR_BG = (135, 206, 235)
COLOR_BALL = (220, 30, 30)
COLOR_TILE = (139, 69, 19)
COLOR_SPIKE = (120, 120, 120)
COLOR_RING = (255, 215, 0)
COLOR_CHECKPOINT = (0, 150, 255)
COLOR_ENEMY = (90, 0, 140)
COLOR_POWERUP = (0, 200, 0)
COLOR_EXIT = (30, 30, 30)
COLOR_TEXT = (255, 255, 255)
```

## 9. Kontrak class (WAJIB diikuti persis)

Nama class, nama method, parameter, nilai kembali, dan atribut publik di bawah ini **tidak boleh diubah** tanpa persetujuan Koordinator. Kontrak inilah yang membuat 7 kelompok bisa bekerja bersamaan tanpa saling menunggu.

Satuan: posisi dan ukuran dalam **piksel**, waktu `dt` dalam **detik**, kecepatan dalam **piksel per detik**.

### 9.1 `game/core/assets.py` — Core

```python
def load_image(name: str, size: tuple[int, int]) -> pygame.Surface | None:
    """Muat assets/images/<name>.png dan ubah ukurannya ke `size`.
    Kembalikan None kalau file tidak ada (TIDAK boleh error)."""

def load_sound(name: str) -> pygame.mixer.Sound | None:
    """Muat assets/sounds/<name>.wav. Kembalikan None kalau tidak ada
    atau kalau mixer tidak aktif (TIDAK boleh error)."""
```

### 9.2 `game/core/game_object.py` — Core

```python
class GameObject:
    """Induk semua objek di dalam game."""

    color: tuple[int, int, int]      # warna cadangan kalau gambar tidak ada (atribut class)
    image_name: str | None           # nama gambar di assets/images (atribut class), None = pakai warna

    def __init__(self, x: float, y: float, w: int = TILE_SIZE, h: int = TILE_SIZE) -> None:
        self.rect: pygame.Rect       # posisi dan ukuran
        self.image: pygame.Surface | None   # hasil load_image(self.image_name, (w, h))
        self.active: bool = True     # False = sudah tidak dipakai (tidak digambar, tidak dicek tabrakan)

    def update(self, dt: float) -> None: ...          # default: tidak melakukan apa-apa
    def draw(self, surface: pygame.Surface, camera: "Camera") -> None: ...
        # gambar self.image (atau kotak self.color) di camera.apply(self.rect), hanya kalau active
    def on_collide(self, ball: "Ball") -> None: ...   # default: tidak melakukan apa-apa
```

### 9.3 `game/core/ball.py` — Core

```python
class Ball(GameObject):
    color = COLOR_BALL
    image_name = "ball"

    def __init__(self, x: float, y: float) -> None:
        self.x: float; self.y: float      # posisi presisi (rect disinkronkan dari sini)
        self.vx: float = 0; self.vy: float = 0
        self.on_ground: bool = False
        self.lives: int = START_LIVES
        self.score: int = 0
        self.rings_collected: int = 0
        self.spawn_point: tuple[float, float] = (x, y)
        self.reached_exit: bool = False
        self.jump_boost_timer: float = 0

    @property
    def is_dead(self) -> bool: ...                 # True kalau lives <= 0

    def handle_input(self, keys) -> None: ...      # keys = pygame.key.get_pressed(); atur vx, panggil jump()
    def jump(self) -> None: ...                    # hanya kalau on_ground; kena boost kalau timer > 0; emit("jump")
    def update(self, dt: float) -> None: ...       # tambah gravitasi ke vy (maks MAX_FALL_SPEED), kurangi timer
    def take_damage(self) -> None: ...             # lives -= 1; kalau masih hidup -> respawn(); emit("hurt")
    def respawn(self) -> None: ...                 # pindah ke spawn_point, vx = vy = 0
    def set_checkpoint(self, x: float, y: float) -> None: ...   # ubah spawn_point; emit("checkpoint")
    def collect_ring(self) -> None: ...            # rings_collected += 1; add_score(RING_SCORE); emit("ring")
    def add_score(self, points: int) -> None: ...
    def add_life(self) -> None: ...                # lives += 1
    def apply_powerup(self, kind: str) -> None: ... # "jump" -> jump_boost_timer = POWERUP_DURATION; "life" -> add_life(); emit("powerup")
    def reset_for_level(self, start: tuple[float, float]) -> None: ...
        # level baru: pindah ke start, spawn_point = start, rings_collected = 0,
        # reached_exit = False, vx = vy = 0, jump_boost_timer = 0.
        # Nyawa dan skor TIDAK direset.
    def emit(self, event_name: str) -> None: ...   # simpan nama kejadian (untuk suara)
    def pop_events(self) -> list[str]: ...         # kembalikan semua kejadian lalu kosongkan daftarnya
```

Nama kejadian yang dipakai `emit()`: `"jump"`, `"hurt"`, `"ring"`, `"checkpoint"`, `"powerup"`.
Suara `exit` **tidak** lewat `emit()`: `Game` memutarnya langsung saat level selesai (§9.8).
Nama ini **sama dengan nama file suara** di `assets/sounds/`.

### 9.4 `game/core/physics.py` — Core

```python
def move_and_collide(ball: Ball, tiles: list["Tile"], dt: float) -> None:
    """Gerakkan bola sumbu X dulu lalu sumbu Y, dorong keluar dari tile yang ditabrak,
    dan atur ball.on_ground. Menabrak atap -> vy = 0."""
```

### 9.5 `game/objects/` — Objek & Rintangan

Semua class di bawah adalah turunan `GameObject`.

| Class | File | Simbol peta | `on_collide(ball)` | Catatan |
|---|---|---|---|---|
| `Tile` | `tile.py` | `#` | tidak melakukan apa-apa | Tabrakannya ditangani `move_and_collide` |
| `Spike` | `spike.py` | `^` | `ball.take_damage()` | |
| `Ring` | `ring.py` | `o` | `ball.collect_ring()`, lalu `self.active = False` | |
| `Checkpoint` | `checkpoint.py` | `C` | kalau belum aktif: `ball.set_checkpoint(self.rect.x, self.rect.y)`, `self.activated = True` | Gambar berganti ke `checkpoint_active` saat aktif |
| `Enemy` | `enemy.py` | `E` | `ball.take_damage()` | Mondar-mandir horizontal sejauh `distance` |
| `FlyingEnemy(Enemy)` | `enemy.py` | `F` | (warisan dari `Enemy`) | Override `update()`: gerak naik-turun |
| `PowerUp` | `powerup.py` | `J` / `L` | `ball.apply_powerup(self.kind)`, lalu `self.active = False` | `kind` = `"jump"` atau `"life"` |
| `ExitDoor` | `exit_door.py` | `X` | `ball.reached_exit = True` | Tidak memanggil `emit()`. `Game` mereset `reached_exit` setiap frame (§9.8), jadi nilainya hanya `True` selama bola menyentuh pintu |

Konstruktor:

```python
Tile(x, y)
Spike(x, y)
Ring(x, y)
Checkpoint(x, y)                      # atribut: activated: bool = False
Enemy(x, y, distance: float = ENEMY_DISTANCE, speed: float = ENEMY_SPEED)
FlyingEnemy(x, y, distance: float = ENEMY_DISTANCE, speed: float = ENEMY_SPEED)
PowerUp(x, y, kind: str)              # atribut: kind
ExitDoor(x, y)
```

`game/objects/__init__.py` meng-export semua class: `from game.objects import Spike, Ring, ...`.

### 9.6 `game/level/` — Level & Kamera

```python
class Level:
    def __init__(self, path: str) -> None:
        self.tiles: list[Tile]               # semua Tile (untuk move_and_collide)
        self.objects: list[GameObject]       # semua objek selain Tile
        self.ball_start: tuple[int, int]     # posisi piksel simbol B
        self.total_rings: int
        self.width: int; self.height: int    # ukuran peta dalam piksel
        # memanggil self.load(path)

    def load(self, path: str) -> None: ...   # baca file peta; peta tidak valid -> ValueError dengan pesan jelas
    def update(self, dt: float) -> None: ... # update semua objek yang active
    def draw(self, surface: pygame.Surface, camera: "Camera") -> None: ...  # gambar tiles lalu objects
    def is_complete(self, ball: Ball) -> bool: ...
        # True kalau ball.reached_exit dan ball.rings_collected >= self.total_rings

def get_level_files() -> list[str]: ...
    # semua game/level/maps/level_*.txt, diurutkan nama

class Camera:
    def __init__(self, level_width: int, level_height: int) -> None:
        self.offset_x: float = 0; self.offset_y: float = 0
    def update(self, target_rect: pygame.Rect) -> None: ...
        # pusatkan target di layar, tapi jangan keluar dari tepi peta
    def apply(self, rect: pygame.Rect) -> pygame.Rect: ...
        # kembalikan rect baru yang sudah digeser offset (untuk digambar)
```

`Level` ada di `level.py` (beserta `get_level_files`), `Camera` di `camera.py`. Keduanya di-export dari `game/level/__init__.py`.

### 9.7 `game/ui/` — UI, Audio & Save

Semua teks memakai font bawaan: `pygame.font.Font(None, ukuran)`.

```python
class MainMenu:
    def handle_event(self, event) -> str | None: ...  # "start" | "quit" | None
    def draw(self, surface, high_score: int) -> None: ...

class PauseMenu:
    def handle_event(self, event) -> str | None: ...  # "resume" (pilihan Lanjut atau tombol Esc) | "menu" | None
    def draw(self, surface) -> None: ...

class HUD:
    def draw(self, surface, ball: Ball, level_number: int, total_rings: int) -> None: ...

class GameOverScreen:
    def handle_event(self, event) -> str | None: ...  # "retry" | "menu" | None
    def draw(self, surface, score: int, high_score: int) -> None: ...

class WinScreen:
    def handle_event(self, event) -> str | None: ...  # "menu" | None
    def draw(self, surface, score: int, high_score: int, new_record: bool) -> None: ...

class AudioManager:
    def __init__(self, enabled: bool = True) -> None: ...
    def play_sound(self, name: str) -> None: ...     # suara tidak ada -> diam saja, TIDAK error
    def play_music(self, name: str = "music", loop: bool = True) -> None: ...
    def stop_music(self) -> None: ...

class SaveManager:
    def __init__(self, path: str = SAVE_FILE) -> None: ...
    def load(self) -> dict: ...                      # file tidak ada/rusak -> {"high_score": 0}
    def save(self, data: dict) -> None: ...
    def get_high_score(self) -> int: ...
    def update_high_score(self, score: int) -> bool: ...  # True kalau rekor baru (dan langsung disimpan)
```

File: `menu.py` (MainMenu, PauseMenu), `hud.py`, `screens.py` (GameOverScreen, WinScreen), `audio.py`, `save_manager.py`. Semua di-export dari `game/ui/__init__.py`.

### 9.8 `game/game.py` — Core (diintegrasikan bersama Koordinator)

```python
class Game:
    def __init__(self) -> None: ...   # init pygame, layar, jam, semua UI, AudioManager, SaveManager
    def run(self) -> None: ...        # loop utama sampai keluar
```

State: `"menu"`, `"playing"`, `"paused"`, `"game_over"`, `"win"`.

Perpindahan state:

| State | Hasil `handle_event()` / kejadian | Pindah ke |
|---|---|---|
| `"menu"` | `"start"` | permainan baru → `"playing"` |
| `"menu"` | `"quit"` | keluar dari game |
| `"playing"` | tombol Esc | `"paused"` |
| `"playing"` | `ball.is_dead` | `"game_over"` |
| `"playing"` | level terakhir selesai | `"win"` |
| `"paused"` | `"resume"` (Lanjut atau Esc) | `"playing"` |
| `"paused"` | `"menu"` | `"menu"` |
| `"game_over"` | `"retry"` | permainan baru → `"playing"` |
| `"game_over"` | `"menu"` | `"menu"` |
| `"win"` | `"menu"` | `"menu"` |

**Permainan baru** = muat level pertama dari `get_level_files()` dan buat `Ball` baru di `level.ball_start` (nyawa `START_LIVES`, skor 0). "Ulangi" dan "Mulai" melakukan hal yang sama.

Sebelum masuk `"game_over"` atau `"win"`, panggil `save.update_high_score(ball.score)`; hasilnya dipakai untuk `new_record` di `WinScreen`.

Suara dan musik yang diputar `Game` (selain kejadian dari `ball.pop_events()`):

| Saat | Panggil |
|---|---|
| Permainan baru dimulai (dari `"menu"` atau `"retry"`) | `audio.play_music()` |
| Level selesai | `audio.play_sound("exit")` |
| Masuk `"game_over"` | `audio.stop_music()`, lalu `audio.play_sound("game_over")` |
| Masuk `"win"` | `audio.stop_music()`, lalu `audio.play_sound("win")` |
| Dari `"paused"` kembali ke `"menu"` | `audio.stop_music()` |

Pause **tidak** menghentikan musik.

Urutan dalam satu frame saat `"playing"`:

```
1. Tangani event (Esc -> "paused")
2. keys = pygame.key.get_pressed(); ball.handle_input(keys)
3. ball.update(dt)
4. move_and_collide(ball, level.tiles, dt)
5. level.update(dt)
6. ball.reached_exit = False   (pintu hanya berlaku selama bola menyentuhnya)
7. untuk setiap obj di level.objects yang active dan bertabrakan dengan ball -> obj.on_collide(ball)
8. kalau ball.rect.top > level.height -> ball.take_damage()
9. untuk setiap nama di ball.pop_events() -> audio.play_sound(nama)
10. camera.update(ball.rect)
11. ball.is_dead -> "game_over";
    level.is_complete(ball) -> audio.play_sound("exit"), lalu level berikutnya
    (Level baru + ball.reset_for_level(level.ball_start)) atau "win" kalau sudah level terakhir
12. Gambar: background, level.draw(), ball.draw(), hud.draw()
```

`main.py`:

```python
from game.game import Game

if __name__ == "__main__":
    Game().run()
```

## 10. Format peta level

Satu karakter = satu petak berukuran `TILE_SIZE` piksel.

| Simbol | Arti |
|---|---|
| `#` | Tile (lantai/dinding) |
| `.` atau spasi | Kosong |
| `B` | Posisi awal bola (**tepat satu**) |
| `o` | Ring |
| `^` | Spike |
| `C` | Checkpoint |
| `E` | Enemy |
| `F` | FlyingEnemy |
| `J` | PowerUp lompat tinggi |
| `L` | PowerUp nyawa |
| `X` | Pintu keluar (**tepat satu**) |

Aturan peta yang valid:
- Semua baris sama panjang.
- Tepi kiri dan kanan berupa `#`.
- Baris paling bawah hanya berisi `#` atau kosong (`.`/spasi). Petak kosong di baris ini adalah **lubang**: bola yang jatuh lewat lubang kena damage (§5).
- Tepat satu `B` dan tepat satu `X`.
- Minimal satu `o`.
- Nama file: `level_01.txt`, `level_02.txt`, dan seterusnya.

Contoh:

```
####################
#..................#
#..o.....o.....F...#
#.....####.........#
#.B..........C..o.X#
#####..^^..#########
#####..#############
```

Di contoh ini, kolom 5–6 adalah lubang yang tembus sampai bawah peta.

## 11. Aset

Semua aset **opsional bagi kode**: kalau file belum ada, game tetap jalan dengan kotak berwarna (§8). Jadi kelompok lain tidak perlu menunggu aset.

**Gambar** (`assets/images/`, PNG transparan, 48×48 kecuali disebut lain):
`ball`, `tile`, `spike`, `ring`, `checkpoint`, `checkpoint_active`, `enemy`, `flying_enemy`, `powerup_jump`, `powerup_life`, `exit`, `background` (960×540).

**Suara** (`assets/sounds/`, WAV kecuali musik):
`jump`, `hurt`, `ring`, `checkpoint`, `powerup`, `exit`, `game_over`, `win`, dan `music.ogg`.

Aset harus buatan sendiri atau berlisensi bebas (misalnya CC0). Catat sumbernya di `assets/CREDITS.md`.

## 12. Urutan kerja (estafet)

| Urutan | Kelompok | Yang dikerjakan | Syarat serah terima ke kelompok berikutnya |
|---|---|---|---|
| 1 | Koordinator | Repo, branch, template, kerangka file | Repo siap, semua anggota bisa clone; kerangka semua file dan class (§7, §9) sudah ada di `dev` |
| 2 | Aset & Dokumen | Diagram UML dari §9 | `docs/UML.md` disetujui Koordinator dan ketua tiap kelompok |
| 3 | Core & Physics | `GameObject`, `Ball`, physics, game loop | `python main.py` menampilkan bola yang bisa gerak dan lompat di lantai; sudah di-merge ke `dev` |
| 4a | Objek & Rintangan | Semua class objek | Semua objek tampil dan efeknya benar di level uji; di-merge ke `dev` |
| 4b | Level & Kamera | `Level`, `Camera`, peta | `level_01` sampai `level_05` bisa dimuat dan dimainkan; kamera mengikuti bola |
| 5 | UI, Audio & Save | Menu, HUD, layar, suara, save | Alur lengkap: menu → main → pause → game over/menang → menu; high score tersimpan |
| 6 | QA & Testing | Uji game gabungan, laporkan bug | Semua bug prioritas tinggi sudah ditutup |
| 7 | Rilis | Koordinator merge ke `main` dan menerbitkan Release `v1.0` di GitHub; Dokumen buat laporan & slide | Release `v1.0` di `main` berisi `BounceBall-windows.zip` (dibuat otomatis oleh workflow `rilis-exe.yml`) |

4a dan 4b berjalan **bersamaan**. Kelompok yang belum gilirannya mengerjakan tugas "sambil menunggu" di file instruksinya masing-masing (`docs/tim/`).

## 13. Aturan Git

- Branch:
  - `main`: hanya rilis. **Tidak ada yang push langsung.**
  - `dev`: hasil gabungan. **Tidak ada yang push langsung.**
  - Branch fitur: `<kelompok>/<fitur>`, misalnya `core/ball-jump`, `objek/spike`, `level/camera`, `ui/hud`, `qa/test-ball`, `aset/sprites`.
  - Perbaikan bug: `fix/<nomor-issue>-<singkat>`, misalnya `fix/12-ring-dobel`.
- Sebelum mulai kerja: `git checkout dev && git pull`, lalu buat branch baru dari `dev`.
- Satu branch = satu fitur kecil. Jangan campur banyak fitur.
- Pesan commit: `<kelompok>: <apa yang diubah>`, misalnya `objek: tambah class Spike`.
- Pull Request ke `dev`:
  - Isi template PR.
  - Minimal **1 review** dari anggota kelompok sendiri.
  - `pytest` harus lulus.
  - Yang menekan tombol merge: **Koordinator**.
- Konflik di file kelompok lain: jangan diselesaikan sendiri, panggil kelompok pemilik atau Koordinator.

## 14. Alur bug

1. QA menemukan bug lalu membuat **Issue** memakai template *Laporan Bug*.
2. QA memberi label `bug`, label kelompok (`tim:koordinator`, `tim:aset`, `tim:core`, `tim:objek`, `tim:level`, `tim:ui`, `tim:qa`), dan prioritas (`prioritas:tinggi` / `sedang` / `rendah`).
3. Kelompok pemilik memperbaiki di branch `fix/...`; PR menulis `Closes #<nomor>`.
4. QA menguji ulang (*retest*) di `dev`. Kalau masih gagal, Issue dibuka lagi dan dikembalikan ke kelompok.
5. Lolos retest: Issue ditutup.

## 15. Definisi "selesai"

Sebuah tugas dianggap selesai kalau:

- [ ] Berjalan tanpa error.
- [ ] Mengikuti kontrak §9 persis.
- [ ] Setiap class dan method punya docstring bahasa Indonesia.
- [ ] Tidak ada angka *hardcode* yang seharusnya dari `config.py`.
- [ ] `pytest` lulus.
- [ ] Sudah di-review dan di-merge ke `dev`.
- [ ] Sudah diuji QA.

## 16. Aturan memakai AI

- AI boleh dipakai sebagai asisten. AI **wajib** mengikuti `AGENTS.md` dan PRD ini.
- Repo ini sudah berisi file aturan untuk Claude Code, Cursor, dan GitHub Copilot. Pengguna ChatGPT memakai prompt pembuka di file instruksi kelompoknya.
- Setiap anggota **wajib paham** kode yang dia commit dan bisa menjelaskannya saat presentasi.
- Saran AI yang melanggar §3 atau §9 harus ditolak.

## 17. Cara menjalankan

```bash
pip install -r requirements.txt
python main.py      # menjalankan game
pytest              # menjalankan semua test
```

## 18. Riwayat perubahan

| Versi | Tanggal | Perubahan |
|---|---|---|
| 1.0 | 2026-11-28 | Versi awal |
| 1.1 | 2026-11-28 | §5, §9.3, §9.5, §9.8: pintu keluar hanya berlaku selama bola menyentuhnya (`Game` mereset `reached_exit` setiap frame); suara `exit` diputar `Game` saat level selesai, bukan lewat `emit()`. §5, §9.8: tabel perpindahan state; "Ulangi" = permainan baru dari level 1. §7: `CLAUDE.md`, `.cursor/`, `assets/CREDITS.md`, serta `AGENTS.md`/`CLAUDE.md` di tiap folder masuk struktur dan tabel kepemilikan |
| 1.2 | 2026-11-28 | §9.3: `reset_for_level()` juga mengembalikan `jump_boost_timer = 0`, supaya efek lompat tinggi tidak terbawa ke level berikutnya (temuan Tim Aset & Dokumen saat membuat UML) |
| 1.3 | 2026-11-29 | §5, §10: baris paling bawah peta boleh punya lubang, supaya aturan "jatuh ke bawah peta" bisa terjadi. §5, §9.7, §9.8: Esc saat pause = Lanjut (`"resume"`). §9.8: tabel suara dan musik yang diputar `Game` (`game_over`, `win`, `play_music()`, `stop_music()`). §7: nama folder root `game-bounce-ball/`. §14: label `tim:koordinator` dan `tim:qa` |
| 1.4 | 2026-12-01 | §7: jumlah anggota disesuaikan dengan sheet pembagian tugas: Koordinator 1 orang, QA & Testing 5 orang (total tetap 25). Instruksi Koordinator dan QA di `docs/tim/` ikut disesuaikan |
| 1.5 | 2026-12-08 | §3, §4, §12: rilis berupa `BounceBall.exe` untuk Windows, dibuat otomatis oleh GitHub Actions dengan `PyInstaller` saat Release diterbitkan. `PyInstaller` hanya untuk build, bukan library game |
