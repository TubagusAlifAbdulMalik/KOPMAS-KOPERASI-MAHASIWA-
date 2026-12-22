"""Fungsi pembantu umum."""

from datetime import date, datetime

BULAN = ("Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember")
BULAN_PENDEK = tuple(b[:3] for b in BULAN)
HARI = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")


def rupiah(jumlah):
    return "Rp {:,}".format(int(jumlah or 0)).replace(",", ".")


def _desimal(angka):
    teks = "{:.1f}".format(angka).replace(".", ",")
    return teks[:-2] if teks.endswith(",0") else teks


def rupiah_singkat(jumlah):
    """Rp 1,2 M / Rp 12,4 jt / Rp 850 rb, untuk kartu ringkasan."""
    n = int(jumlah or 0)
    if n >= 1_000_000_000:
        return "Rp {} M".format(_desimal(n / 1_000_000_000))
    if n >= 1_000_000:
        return "Rp {} jt".format(_desimal(n / 1_000_000))
    if n >= 1_000:
        return "Rp {} rb".format(_desimal(n / 1_000))
    return "Rp {}".format(n)


def tanggal_panjang(d=None):
    d = d or date.today()
    return "{}, {} {} {}".format(HARI[d.weekday()], d.day, BULAN[d.month - 1], d.year)


def waktu_relatif(teks, sekarang=None):
    """'2026-11-26 09:10' atau '2026-11-26' -> '5 menit lalu', 'Kemarin', dst."""
    sekarang = sekarang or datetime.now()
    try:
        if len(teks) > 10:
            waktu = datetime.strptime(teks[:16], "%Y-%m-%d %H:%M")
        else:
            waktu = datetime.strptime(teks[:10], "%Y-%m-%d")
    except ValueError:
        return teks
    selisih = sekarang - waktu
    detik = int(selisih.total_seconds())
    if len(teks) > 10 and 0 <= detik < 86400:
        if detik < 3600:
            return "{} menit lalu".format(max(detik // 60, 1))
        return "{} jam lalu".format(detik // 3600)
    hari = (sekarang.date() - waktu.date()).days
    if hari <= 0:
        return "Hari ini"
    if hari == 1:
        return "Kemarin"
    if hari < 7:
        return "{} hari lalu".format(hari)
    return "{} {}".format(waktu.day, BULAN_PENDEK[waktu.month - 1])
