"""Mengelola penyimpanan high score permainan."""

import json
import os

from game.config import SAVE_FILE


class SaveManager:
    """Membaca dan menyimpan high score ke file JSON."""

    def __init__(self, path: str = SAVE_FILE) -> None:
        """Menyimpan lokasi file yang akan digunakan."""
        self.path = path

    def load(self) -> dict:
        """Membaca data save; data yang tidak valid dianggap belum memiliki rekor."""
        try:
            with open(self.path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, ValueError):
            return {"high_score": 0}

        if not isinstance(data, dict):
            return {"high_score": 0}

        if type(data.get("high_score")) is not int:
            return {"high_score": 0}

        return data

    def save(self, data: dict) -> None:
        """Menulis data save ke file dalam format JSON."""
        folder = os.path.dirname(self.path)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def get_high_score(self) -> int:
        """Mengambil nilai high score yang tersimpan."""
        data = self.load()
        return data["high_score"]

    def update_high_score(self, score: int) -> bool:
        """Menyimpan skor jika lebih tinggi daripada rekor saat ini."""
        if score > self.get_high_score():
            self.save({"high_score": score})
            return True

        return False
