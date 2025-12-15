import tkinter as tk
from storage import load_data, save_data

FILE = "kamar.json"

# ===============================
# HOVER EFFECT (GLOBAL)
# ===============================
def add_hover(widget, normal_bg, hover_bg, normal_border, hover_border):
    def enter(e):
        widget.config(bg=hover_bg, highlightbackground=hover_border)
    def leave(e):
        widget.config(bg=normal_bg, highlightbackground=normal_border)
    widget.bind("<Enter>", enter)
    widget.bind("<Leave>", leave)

# ===============================
# MENU KAMAR
# ===============================
def menu(frame, clear):
    clear()
    data = load_data(FILE)

    # ===== CANVAS + SCROLL =====
    canvas = tk.Canvas(frame, bg="#020617", highlightthickness=0)
    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)

    container = tk.Frame(canvas, bg="#020617")

    def resize(event):
        canvas.configure(scrollregion=canvas.bbox("all"))
        canvas.itemconfig("inner", width=canvas.winfo_width())

    container.bind("<Configure>", resize)

    canvas.create_window((0, 0), window=container, anchor="nw", tags="inner")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # ===== HEADER =====
    tk.Label(
        container,
        text="ROOM DASHBOARD",
        font=("Segoe UI", 28, "bold"),
        fg="#22c55e",
        bg="#020617"
    ).pack(anchor="w", padx=30, pady=(30, 5))

    tk.Label(
        container,
        text="Manajemen kamar rawat inap",
        font=("Segoe UI", 12),
        fg="#94a3b8",
        bg="#020617"
    ).pack(anchor="w", padx=30, pady=(0, 20))

    # ===== INPUT PANEL =====
    panel = tk.Frame(container, bg="#020a1a")
    panel.pack(fill="x", padx=30)

    def field(label):
        tk.Label(
            panel, text=label,
            fg="white", bg="#020a1a",
            font=("Segoe UI", 11)
        ).pack(anchor="w", padx=20, pady=(12, 0))

        e = tk.Entry(
            panel,
            bg="#020617",
            fg="white",
            insertbackground="white",
            font=("Segoe UI", 11)
        )
        e.pack(fill="x", padx=20, pady=6)
        return e

    nomor = field("Nomor Kamar")
    kelas = field("Kelas Kamar")

    status = tk.StringVar(value="Tersedia")
    tk.Label(
        panel, text="Status Kamar",
        fg="white", bg="#020a1a"
    ).pack(anchor="w", padx=20)

    tk.OptionMenu(panel, status, "Tersedia", "Terisi")\
        .pack(anchor="w", padx=20, pady=(0, 12))

    def simpan():
        if not nomor.get() or not kelas.get():
            return
        data.append({
            "nomor": nomor.get(),
            "kelas": kelas.get(),
            "status": status.get()
        })
        save_data(FILE, data)
        menu(frame, clear)

    btn = tk.Button(
        panel,
        text="💾 SIMPAN KAMAR",
        bg="#22c55e",
        fg="#020617",
        font=("Segoe UI", 12, "bold"),
        bd=0,
        pady=12,
        command=simpan
    )
    btn.pack(anchor="e", padx=20, pady=20)

    add_hover(btn, "#22c55e", "#16a34a", "#22c55e", "#22c55e")

    # ===== GRID DATA =====
    grid = tk.Frame(container, bg="#020617")
    grid.pack(fill="both", expand=True, padx=30, pady=30)

    if not data:
        tk.Label(
            grid,
            text="BELUM ADA DATA KAMAR",
            font=("Segoe UI", 16, "bold"),
            fg="#64748b",
            bg="#020617"
        ).pack(pady=50)
        return

    cols = 3
    for i, k in enumerate(data):
        border = "#22c55e" if k["status"] == "Tersedia" else "#ef4444"

        card = tk.Frame(
            grid,
            bg="#020a1a",
            width=300,
            height=170,
            highlightbackground=border,
            highlightthickness=2
        )
        card.grid(row=i // cols, column=i % cols, padx=20, pady=20)
        card.pack_propagate(False)

        add_hover(
            card,
            "#020a1a",
            "#020f2a",
            border,
            "#38bdf8"
        )

        tk.Label(
            card,
            text=f"KAMAR {k['nomor']}",
            fg="white",
            bg=card["bg"],
            font=("Segoe UI", 16, "bold")
        ).pack(anchor="w", padx=15, pady=(18, 6))

        tk.Label(
            card,
            text=f"Kelas : {k['kelas']}",
            fg="#cbd5f5",
            bg=card["bg"],
            font=("Segoe UI", 12)
        ).pack(anchor="w", padx=15)

        tk.Label(
            card,
            text=f"Status : {k['status']}",
            fg=border,
            bg=card["bg"],
            font=("Segoe UI", 12, "bold")
        ).pack(anchor="w", padx=15, pady=(8, 0))
