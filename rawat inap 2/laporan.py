import tkinter as tk
from storage import load_data

def dashboard(frame, clear):
    clear()

    pasien = load_data("pasien.json")
    kamar = load_data("kamar.json")
    rawat = load_data("rawatinap.json")

    total_pasien = len(pasien)
    total_kamar = len(kamar)
    kamar_terisi = len([k for k in kamar if k.get("status") == "Terisi"])
    rawat_aktif = len(rawat)

    # ================= CANVAS (VERTICAL ONLY) =================
    canvas = tk.Canvas(frame, bg="#020617", highlightthickness=0)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)

    content = tk.Frame(canvas, bg="#020617")

    def resize(e):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig("inner", width=canvas.winfo_width())

    content.bind("<Configure>", resize)

    canvas.create_window((0, 0), window=content, anchor="nw", tags="inner")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ================= HEADER =================
    tk.Label(
        content,
        text="LAPORAN MANAJERIAL RAWAT INAP",
        font=("Segoe UI", 30, "bold"),
        fg="#38bdf8",
        bg="#020617"
    ).pack(anchor="w", padx=40, pady=(35, 5))

    tk.Label(
        content,
        text="Ringkasan evaluasi operasional sistem",
        font=("Segoe UI", 13),
        fg="#94a3b8",
        bg="#020617"
    ).pack(anchor="w", padx=40, pady=(0, 35))

    # ================= STAT BLOK (VERTIKAL, BUKAN GRID) =================
    def stat_block(title, value, color):
        box = tk.Frame(
            content,
            bg="#020a1a",
            highlightbackground=color,
            highlightthickness=2
        )
        box.pack(fill="x", padx=40, pady=12)

        tk.Label(
            box, text=title,
            fg="#94a3b8", bg="#020a1a",
            font=("Segoe UI", 11)
        ).pack(anchor="w", padx=20, pady=(15, 0))

        tk.Label(
            box, text=value,
            fg=color, bg="#020a1a",
            font=("Segoe UI", 26, "bold")
        ).pack(anchor="w", padx=20, pady=(0, 15))

    stat_block("TOTAL PASIEN", total_pasien, "#22c55e")
    stat_block("TOTAL KAMAR", total_kamar, "#38bdf8")
    stat_block("KAMAR TERISI", kamar_terisi, "#ef4444")
    stat_block("RAWAT INAP AKTIF", rawat_aktif, "#facc15")

    # ================= ANALISIS =================
    okupansi = int((kamar_terisi / total_kamar) * 100) if total_kamar else 0

    analisis = tk.Frame(content, bg="#020a1a")
    analisis.pack(fill="x", padx=40, pady=40)

    tk.Label(
        analisis,
        text="ANALISIS SISTEM",
        fg="#38bdf8",
        bg="#020a1a",
        font=("Segoe UI", 16, "bold")
    ).pack(anchor="w", padx=20, pady=(20, 10))

    tk.Label(
        analisis,
        text=(
            f"Tingkat hunian kamar saat ini sebesar {okupansi}%. "
            "Laporan ini digunakan sebagai bahan evaluasi manajemen "
            "untuk pengambilan keputusan dan peningkatan layanan."
        ),
        fg="#e5e7eb",
        bg="#020a1a",
        font=("Segoe UI", 12),
        wraplength=900,
        justify="left"
    ).pack(anchor="w", padx=20, pady=(0, 25))

    # ================= FOOTER =================
    tk.Label(
        content,
        text="Laporan Manajerial • Sistem Informasi Rawat Inap • AIZH",
        fg="#64748b",
        bg="#020617",
        font=("Segoe UI", 11)
    ).pack(anchor="e", padx=40, pady=(0, 30))
