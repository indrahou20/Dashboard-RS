import tkinter as tk
from storage import load_data, save_data

FILE = "rawatinap.json"

def menu(frame, clear):
    clear()
    rawat = load_data(FILE)
    pasien = load_data("pasien.json")
    kamar = load_data("kamar.json")

    # ===== SCROLL ROOT =====
    canvas = tk.Canvas(frame, bg="#020617", highlightthickness=0)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    scroll_frame = tk.Frame(canvas, bg="#020617")

    scroll_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ===== TITLE =====
    tk.Label(
        scroll_frame,
        text="INPATIENT MANAGEMENT",
        font=("Segoe UI", 28, "bold"),
        fg="#ef4444",
        bg="#020617"
    ).pack(anchor="w", padx=40, pady=(30, 5))

    tk.Label(
        scroll_frame,
        text="Active inpatient treatment monitoring",
        font=("Segoe UI", 12),
        fg="#94a3b8",
        bg="#020617"
    ).pack(anchor="w", padx=40, pady=(0, 25))

    # ===== INPUT PANEL =====
    panel = tk.Frame(scroll_frame, bg="#020a1a")
    panel.pack(fill="x", padx=40)

    pasien_var = tk.StringVar()
    kamar_var = tk.StringVar()

    def label(text):
        tk.Label(panel, text=text, fg="white", bg="#020a1a").pack(anchor="w", padx=20, pady=(12, 0))

    label("Nama Pasien")
    tk.OptionMenu(panel, pasien_var, *[p["nama"] for p in pasien]).pack(anchor="w", padx=20)

    label("Nomor Kamar")
    tk.OptionMenu(panel, kamar_var, *[k["nomor"] for k in kamar]).pack(anchor="w", padx=20)

    label("Lama Inap (hari)")
    lama = tk.Entry(panel, bg="#020617", fg="white", insertbackground="white")
    lama.pack(fill="x", padx=20, pady=(0, 10))

    def simpan():
        if not pasien_var.get() or not kamar_var.get():
            return
        rawat.append({
            "pasien": pasien_var.get(),
            "kamar": kamar_var.get(),
            "lama": lama.get()
        })
        save_data(FILE, rawat)
        menu(frame, clear)

    tk.Button(
        panel,
        text="🚀 MULAI RAWAT INAP",
        bg="#ef4444",
        fg="white",
        font=("Segoe UI", 12, "bold"),
        bd=0, pady=12,
        command=simpan
    ).pack(anchor="e", padx=20, pady=20)

    # ===== CARD GRID =====
    grid = tk.Frame(scroll_frame, bg="#020617")
    grid.pack(fill="both", expand=True, padx=40, pady=30)

    if not rawat:
        tk.Label(
            grid,
            text="BELUM ADA PASIEN RAWAT INAP",
            font=("Segoe UI", 16, "bold"),
            fg="#64748b",
            bg="#020617"
        ).pack(pady=40)
        return

    cols = 3
    for i, r in enumerate(rawat):
        card = tk.Frame(
            grid,
            bg="#020a1a",
            width=340,
            height=180,
            highlightbackground="#ef4444",
            highlightthickness=2
        )
        card.grid(row=i // cols, column=i % cols, padx=20, pady=20)
        card.pack_propagate(False)

        tk.Label(card, text=r["pasien"], fg="white",
                 bg="#020a1a", font=("Segoe UI", 18, "bold")).pack(anchor="w", padx=15, pady=(15, 5))

        tk.Label(card, text=f"Kamar: {r['kamar']}", fg="#cbd5f5",
                 bg="#020a1a", font=("Segoe UI", 12)).pack(anchor="w", padx=15)

        tk.Label(card, text=f"Lama Inap: {r['lama']} hari",
                 fg="#fca5a5",
                 bg="#020a1a", font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=15, pady=(10, 0))
