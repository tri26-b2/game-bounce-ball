# Kelompok 1 · Koordinator (1 orang)

**Peran:** menjaga semua kelompok tetap di jalur. Koordinator memegang repo, menggabungkan kode, dan menjadi satu-satunya pihak yang boleh mengubah PRD.

## Posisi dalam estafet

- **Urutan:** 1 (paling pertama)
- **Menunggu:** tidak ada
- **Ditunggu oleh:** semua kelompok. Tidak ada yang bisa mulai coding sebelum repo dan kerangka file siap.

## File milikmu

`main.py`, `requirements.txt`, `AGENTS.md`, `CLAUDE.md`, `.github/`, `.cursor/`, `game/__init__.py`, `docs/PRD.md`, `docs/tim/`, serta `AGENTS.md` dan `CLAUDE.md` di semua folder.

Sekali di awal proyek, Koordinator juga membuat **kerangka** file di semua folder (lihat checklist). Setelah itu, folder kelompok lain bukan milikmu lagi.

## Fokus kerja

Koordinator dipegang **1 orang** yang mengerjakan dua peran sekaligus:

| Peran | Fokus |
|---|---|
| Admin repo | Branch, proteksi, label, review & merge Pull Request |
| Integrasi & progres | Rapat, papan progres, menjaga PRD, membantu kelompok yang macet |

Supaya tidak kewalahan, libatkan **ketua tiap kelompok**: mereka memantau progres dan review di kelompoknya, lalu melapor ke Koordinator.

## Checklist tugas

### Tahap 1 — Menyiapkan proyek
- [ ] Buat repo GitHub, undang semua 25 anggota.
- [x] Taruh semua file dokumen ini di repo (PRD, AGENTS.md, instruksi kelompok, template).
- [x] Buat branch `dev` dari `main`.
- [ ] Aktifkan proteksi branch `main` dan `dev`: wajib lewat Pull Request, minimal 1 review.
- [ ] Buat label: `bug`, `tim:koordinator`, `tim:aset`, `tim:core`, `tim:objek`, `tim:level`, `tim:ui`, `tim:qa`, `prioritas:tinggi`, `prioritas:sedang`, `prioritas:rendah`, `perubahan-kontrak`.
- [x] Buat **kerangka file** sesuai PRD §7 dan §9: setiap file berisi class dan method dengan docstring dan `pass` / `raise NotImplementedError`, tanpa logika. Kerangka ini membuat kelompok lain bisa `import` sejak hari pertama.
- [x] Pastikan `python main.py` dan `pytest` bisa dijalankan tanpa error import.
- [ ] Buat GitHub Project (papan Kanban): kolom *To do*, *Sedang dikerjakan*, *Review*, *QA*, *Selesai*.
- [ ] Minta tiap kelompok memilih 1 ketua; catat nama anggota per kelompok di README.

### Tahap 2–5 — Menjaga jalannya proyek
- [ ] Review dan merge Pull Request ke `dev`. Tolak PR yang mengubah file di luar folder kelompoknya.
- [ ] Rapat rutin dengan ketua kelompok: apa yang selesai, apa yang macet, siapa menunggu siapa.
- [ ] Umumkan setiap kali satu kelompok **lulus serah terima** (PRD §12) supaya kelompok berikutnya mulai.
- [ ] Tangani Issue berlabel `perubahan-kontrak`: setujui atau tolak, lalu perbarui PRD dan beri tahu semua kelompok.
- [ ] Bantu menyelesaikan konflik merge antar kelompok.

### Tahap 7 — Rilis
- [ ] Pastikan semua Issue `prioritas:tinggi` sudah ditutup dan QA menyetujui.
- [ ] Buat Pull Request `dev` → `main`, lalu merge.
- [ ] Di GitHub: **Releases → Draft a new release** → tag baru `v1.0` (target `main`) → judul `Bounce Ball v1.0` → isi catatan rilis → **Publish release**.
- [ ] Tunggu workflow **Build exe Windows** selesai di tab **Actions** (±5 menit). File `BounceBall.exe` dan `BounceBall-windows.zip` otomatis muncul di halaman Release.
- [ ] Unduh zip itu, jalankan `BounceBall.exe` di Windows, dan pastikan game bisa dimainkan dari menu sampai menang.
- [ ] Mau mencoba build tanpa membuat Release? Tab **Actions → Build exe Windows → Run workflow**; hasilnya ada di bagian **Artifacts**.

## Aturan khusus Koordinator

- Kamu **penjaga kontrak**. Perubahan kontrak hanya disetujui kalau benar-benar perlu, dan selalu diumumkan.
- Jangan menulis fitur milik kelompok lain, walaupun mereka lambat. Bantu mereka, jangan ambil alih.
- Fitur cadangan (PRD §6) baru dibuka setelah semua fitur wajib selesai.

## Serah terima

Kamu lulus Tahap 1 kalau: repo siap, semua anggota bisa clone, branch `dev` terproteksi, kerangka semua file ada di `dev`, dan `python main.py` berjalan tanpa error import.

## Prompt pembuka untuk ChatGPT

Salin ke awal percakapan, lalu tempel isi `AGENTS.md` dan `docs/PRD.md`:

```
Kamu membantu Koordinator proyek game Bounce Ball (Python + Pygame, 25 mahasiswa, 7 kelompok).
Ikuti aturan di AGENTS.md dan PRD.md yang saya tempel di bawah. Tugasmu hanya membantu tugas Koordinator:
menyiapkan repo, membuat kerangka file sesuai kontrak PRD §9 (class dan method kosong, tanpa logika),
template GitHub, dan mengelola alur kerja. Jangan menulis logika game milik kelompok lain.
Jangan mengubah kontrak class kecuali saya minta secara eksplisit.

[tempel AGENTS.md]
[tempel docs/PRD.md]
```
