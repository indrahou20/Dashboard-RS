import tkinter as tk
import laporan, pasien, kamar, rawatinap

# ================= ROOT =================
root = tk.Tk()
root.title("AIZH | Sistem Informasi Rawat Inap")

# FULLSCREEN GAME MODE
root.attributes("-fullscreen", True)

def exit_game(event=None):
    root.attributes("-fullscreen", False)
    root.destroy()

root.bind("<Escape>", exit_game)

# ================= BACKGROUND =================
canvas = tk.Canvas(root, highlightthickness=0, bg="#020617")
canvas.pack(fill="both", expand=True)

# ================= MAIN FRAME =================
main = tk.Frame(canvas, bg="#020617")
canvas.create_window(0, 0, anchor="nw", window=main, width=root.winfo_screenwidth(), height=root.winfo_screenheight())

# ================= HEADER =================
header = tk.Frame(main, bg="#020617", height=110)
header.pack(fill="x")

tk.Label(
    header,
    text="AIZH",
    font=("Segoe UI", 48, "bold"),
    fg="#38bdf8",
    bg="#020617"
).pack(side="left", padx=50)

tk.Label(
    header,
    text="SISTEM INFORMASI RAWAT INAP",
    font=("Segoe UI", 18, "bold"),
    fg="#e5e7eb",
    bg="#020617"
).pack(side="left")

tk.Frame(main, bg="#38bdf8", height=3).pack(fill="x")

# ================= BODY =================
body = tk.Frame(main, bg="#020617")
body.pack(expand=True, fill="both", padx=40, pady=30)

# ================= SIDEBAR =================
sidebar = tk.Frame(body, bg="#020617", width=320)
sidebar.pack(side="left", fill="y")

tk.Label(
    sidebar,
    text="MAIN MENU",
    font=("Segoe UI", 12, "bold"),
    fg="#64748b",
    bg="#020617"
).pack(anchor="w", padx=20, pady=(10, 30))

def menu_btn(text, cmd):
    b = tk.Button(
        sidebar,
        text=text,
        font=("Segoe UI", 16, "bold"),
        fg="#e5e7eb",
        bg="#020617",
        activebackground="#38bdf8",
        activeforeground="#020617",
        bd=0,
        pady=20,
        anchor="w",
        command=cmd
    )
    b.pack(fill="x", pady=8)
    return b

# ================= CONTENT =================
content = tk.Frame(body, bg="#020617")
content.pack(side="right", expand=True, fill="both")

def clear_content():
    for w in content.winfo_children():
        w.destroy()

# ================= MENU =================
menu_btn("🎮  DASHBOARD", lambda: laporan.dashboard(content, clear_content))
menu_btn("👤  DATA PASIEN", lambda: pasien.menu(content, clear_content))
menu_btn("🛏️  DATA KAMAR", lambda: kamar.menu(content, clear_content))
menu_btn("🏥  RAWAT INAP", lambda: rawatinap.menu(content, clear_content))
menu_btn("📊  LAPORAN", lambda: laporan.menu(content, clear_content))

tk.Frame(sidebar, bg="#020617").pack(expand=True)

menu_btn("❌  EXIT GAME", root.destroy)

# ================= DEFAULT SCREEN =================
laporan.dashboard(content, clear_content)

root.mainloop()
