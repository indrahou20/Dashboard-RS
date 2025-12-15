import tkinter as tk
from storage import load_data, save_data

FILE = "pasien.json"

def menu(frame, clear):
    clear()
    data = load_data(FILE)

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
        text="PATIENT MANAGEMENT",
        font=("Segoe UI", 28, "bold"),
        fg="#38bdf8",
        bg="#020617"
    ).pack(anchor="w", padx=40, pady=(30, 5))

    tk.Label(
        scroll_frame,
        text="Manage inpatient patient data",
        font=("Segoe UI", 12),
        fg="#94a3b8",
        bg="#020617"
    ).pack(anchor="w", padx=40, pady=(0, 25))

    # ===== INPUT PANEL =====
    panel = tk.Frame(scroll_frame, bg="#020a1a")
    panel.pack(fill="x", padx=40)

    def field(label):
        tk.Label(
            panel, text=label,
            fg="white", bg="#020a1a"
        ).pack(anchor="w", padx=20, pady=(12, 0))

        e = tk.Entry(
            panel,
            bg="#020617",
            fg="white",
            insertbackground="white",
            font=("Segoe UI", 11)
        )
        e.pack(fill="x", padx=20, pady=5)
        return e

    nama = field("Nama Pasien")
    umur = field("Umur")
    alamat = field("Alamat")
    diagnosa = field("Diagnosa Penyakit")   # ✅ BARU

    def simpan():
        if not nama.get():
            return
        data.append({
            "nama": nama.get(),
            "umur": umur.get(),
            "alamat": alamat.get(),
            "diagnosa": diagnosa.get()      # ✅ SIMPAN
        })
        save_data(FILE, data)
        menu(frame, clear)

    tk.Button(
        panel,
        text="➕ SIMPAN PASIEN",
        bg="#38bdf8",
        fg="#020617",
        font=("Segoe UI", 12, "bold"),
        bd=0,
        pady=12,
        command=simpan
    ).pack(anchor="e", padx=20, pady=20)

    # ===== CARD GRID =====
    grid = tk.Frame(scroll_frame, bg="#020617")
    grid.pack(fill="both", expand=True, padx=40, pady=30)

    if not data:
        tk.Label(
            grid,
            text="BELUM ADA DATA PASIEN",
            font=("Segoe UI", 16, "bold"),
            fg="#64748b",
            bg="#020617"
        ).pack(pady=40)
        return

    cols = 3
    for i, p in enumerate(data):
        card = tk.Frame(
            grid,
            bg="#020a1a",
            width=320,
            height=190,
            highlightbackground="#38bdf8",
            highlightthickness=2
        )
        card.grid(row=i // cols, column=i % cols, padx=20, pady=20)
        card.pack_propagate(False)

        # ===== CARD CONTENT =====
        tk.Label(
            card,
            text=p["nama"],
            fg="white",
            bg="#020a1a",
            font=("Segoe UI", 18, "bold")
        ).pack(anchor="w", padx=15, pady=(15, 5))

        tk.Label(
            card,
            text=f"Umur: {p['umur']} tahun",
            fg="#cbd5f5",
            bg="#020a1a",
            font=("Segoe UI", 12)
        ).pack(anchor="w", padx=15)

        tk.Label(
            card,
            text=f"Diagnosa: {p.get('diagnosa', '-')}",
            fg="#38bdf8",
            bg="#020a1a",
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=15, pady=(5, 0))

        tk.Label(
            card,
            text=p["alamat"],
            fg="#94a3b8",
            bg="#020a1a",
            font=("Segoe UI", 11),
            wraplength=280,
            justify="left"
        ).pack(anchor="w", padx=15, pady=(5, 10))
