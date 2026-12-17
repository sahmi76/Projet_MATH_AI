import tkinter as tk
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "TP_Labyrinthe_hante"

def jouer(carte):
    subprocess.Popen(
        [sys.executable, str(PROJECT / "jeu.py"),
         f"cartes/{carte}.txt"],
        cwd=PROJECT
    )

app = tk.Tk()
app.iconbitmap(str(ROOT / 'logo.ico'))
app.title("Le Labyrinthe hante")
app.geometry("760x460")
app.resizable(False, False)
app.configure(bg="#242437")

tk.Label(
    app, text="MATHEMATIQUES & INTELLIGENCE ARTIFICIELLE",
    font=("Segoe UI", 10), bg="#242437", fg="#aaaabc"
).pack(pady=(30, 10))

tk.Label(
    app, text="LE LABYRINTHE HANTE",
    font=("Segoe UI", 28, "bold"),
    bg="#242437", fg="#f4d66c"
).pack()

tk.Label(
    app, text="BFS  |  Dijkstra  |  A*",
    font=("Segoe UI", 13), bg="#242437", fg="white"
).pack(pady=10)

tk.Label(
    app, text="Choisissez votre carte",
    font=("Segoe UI", 16, "bold"),
    bg="#242437", fg="white"
).pack(pady=20)

frame = tk.Frame(app, bg="#242437")
frame.pack()

for name, description, color in [
    ("Manoir", "Couloirs et obstacles", "#426ba7"),
    ("Marais", "Terrains et couts variables", "#397e60")
]:
    panel = tk.Frame(frame, bg="#34344a", padx=25, pady=18)
    panel.pack(side="left", padx=12)

    tk.Label(
        panel, text=name, font=("Segoe UI", 21, "bold"),
        bg="#34344a", fg="white"
    ).pack()

    tk.Label(
        panel, text=description, font=("Segoe UI", 10),
        bg="#34344a", fg="#bcbccd"
    ).pack(pady=8)

    tk.Button(
        panel, text="JOUER", font=("Segoe UI", 12, "bold"),
        bg=color, fg="white", relief="flat", width=18,
        cursor="hand2", command=lambda n=name: jouer(n.lower())
    ).pack(pady=8)

tk.Button(
    app, text="Quitter", command=app.destroy,
    font=("Segoe UI", 11), bg="#44445a", fg="white",
    relief="flat", width=15, cursor="hand2"
).pack(pady=25)

app.mainloop()

