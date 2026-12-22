"""KOPMAS Polimedia (versi web): jalankan file ini, aplikasi otomatis terbuka di Chrome."""

import os
import shutil
import subprocess
import sys
import threading
import webbrowser

from app import buat_app
from database import DBError, init_db

HOST = os.environ.get("KOPMAS_HOST", "127.0.0.1")
PORT = int(os.environ.get("KOPMAS_PORT", "8000"))


def cari_chrome():
    """Lokasi Chrome/Chromium di Windows, macOS, atau Linux (None bila tidak ketemu)."""
    for nama in ("chrome", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        jalur = shutil.which(nama)
        if jalur:
            return jalur
    kandidat = [
        os.path.join(os.environ.get(var, ""), "Google", "Chrome", "Application", "chrome.exe")
        for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")
    ] + ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    return next((j for j in kandidat if os.path.exists(j)), None)


def buka_browser(url):
    """Buka di Chrome; bila Chrome tidak ada, pakai browser bawaan sistem."""
    chrome = cari_chrome()
    if chrome:
        try:
            subprocess.Popen([chrome, url])
            return
        except OSError:
            pass
    webbrowser.open(url)


if __name__ == "__main__":
    try:
        init_db()
    except DBError as error:
        print("Tidak bisa terhubung ke MySQL.\n"
              "Pastikan MySQL (XAMPP/Laragon) sudah menyala dan user/password di database.py benar.\n\n"
              "{}".format(error))
        sys.exit(1)
    url = "http://{}:{}".format(HOST, PORT)
    print("KOPMAS Polimedia berjalan di {} (tekan Ctrl+C untuk berhenti)".format(url))
    threading.Timer(1.0, buka_browser, args=(url,)).start()
    buat_app().run(host=HOST, port=PORT, debug=False)
