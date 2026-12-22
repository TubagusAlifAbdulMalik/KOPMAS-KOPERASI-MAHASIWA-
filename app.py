"""Pabrik aplikasi web Flask untuk KOPMAS Polimedia."""

import os
import secrets

from flask import Flask, render_template

from database import DBError
from utils import rupiah, rupiah_singkat, tanggal_panjang
from views import auth, crud, dashboard, kasir, laporan, simpanan


def buat_app():
    app = Flask(__name__)
    # Kunci session acak tiap server dinyalakan (login hilang saat server dimatikan).
    app.secret_key = os.environ.get("KOPMAS_SECRET_KEY") or secrets.token_hex(32)
    app.jinja_env.filters["rupiah"] = rupiah
    app.jinja_env.filters["rupiah_singkat"] = rupiah_singkat

    for modul in (auth, dashboard, crud, simpanan, kasir, laporan):
        app.register_blueprint(modul.bp)

    @app.context_processor
    def sisipkan_user():
        """Tersedia di semua template: user, menu sidebar sesuai peran, tanggal hari ini."""
        user = auth.user_login()
        return {"user": user, "menu_samping": dashboard.menu_untuk(user), "tanggal_hari_ini": tanggal_panjang()}

    @app.errorhandler(403)
    def dilarang(_e):
        return render_template("galat.html", kode=403, judul="Akses ditolak",
                               pesan="Peran Anda tidak boleh membuka halaman ini."), 403

    @app.errorhandler(404)
    def tidak_ada(_e):
        return render_template("galat.html", kode=404, judul="Halaman tidak ditemukan",
                               pesan="Alamat yang Anda buka tidak tersedia."), 404

    @app.errorhandler(DBError)
    def galat_db(e):
        return render_template("galat.html", kode=500, judul="Database bermasalah",
                               pesan="Tidak bisa terhubung ke MySQL. Pastikan MySQL (XAMPP/Laragon) "
                                     "menyala dan user/password di database.py benar. ({})".format(e)), 500

    return app
