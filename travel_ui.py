import tkinter as tk
from tkinter import ttk

BG = "#f4f7fb"
CARD_BG = "#ffffff"
ACCENT = "#2e8dfd"
TEXT_DARK = "#111111"

root = tk.Tk()
root.title("Travel Agency")
root.geometry("1100x800")
root.configure(bg=BG)

# ---------- HEADER + NAV ----------
header = tk.Frame(root, bg=CARD_BG)
header.pack(fill="x", padx=40, pady=20)

topbar = tk.Frame(header, bg=CARD_BG)
topbar.pack(fill="x", pady=(10, 20))

tk.Label(topbar, text="Travel agency.", bg=CARD_BG,
         fg=TEXT_DARK, font=("Segoe UI", 14, "bold")).pack(side="left")

nav = tk.Frame(topbar, bg=CARD_BG)
nav.pack(side="left", padx=80)
for item in ["Flights", "Hotel", "Trains", "Buses", "Cabs"]:
    tk.Label(nav, text=item, bg=CARD_BG,
             fg="#666", font=("Segoe UI", 10)).pack(side="left", padx=15)

tk.Button(topbar, text="Sign In", bg="black", fg="white",
          bd=0, padx=20, pady=6,
          font=("Segoe UI", 10, "bold")).pack(side="right")

# Titre + avion
hero = tk.Frame(header, bg=CARD_BG)
hero.pack(fill="x", pady=(0, 20))

tk.Label(hero, text="READY TAKE-OFF",
         bg=CARD_BG, fg="#999", font=("Segoe UI", 10)).pack()

tk.Label(hero,
         text="CONVENIENT ONLINE\nFLIGHT BOOKING SERVICES",
         bg=CARD_BG, fg=TEXT_DARK,
         font=("Segoe UI", 22, "bold"),
         justify="center").pack(pady=10)

plane = tk.Frame(hero, bg="#e3f1ff", width=500, height=140)
plane.pack(pady=10)
plane.pack_propagate(False)
tk.Label(plane, text="3D PLANE IMAGE", bg="#e3f1ff",
         fg="#336", font=("Segoe UI", 12, "bold")).place(relx=0.5, rely=0.5, anchor="center")

# ---------- FORMULAIRE VOLS ----------
form_wrap = tk.Frame(header, bg=CARD_BG)
form_wrap.pack(pady=(10, 10))

form = tk.Frame(form_wrap, bg="#f6f9ff")
form.pack(padx=10, pady=10)

def field(parent, label, default=""):
    f = tk.Frame(parent, bg="#f6f9ff")
    tk.Label(f, text=label, bg="#f6f9ff",
             fg="#777", font=("Segoe UI", 9)).pack(anchor="w")
    e = ttk.Entry(f, width=20)
    e.insert(0, default)
    e.pack()
    return f, e

radio_frame = tk.Frame(form, bg="#f6f9ff")
radio_frame.grid(row=0, column=0, columnspan=4, pady=(0, 10), sticky="w")
trip_var = tk.StringVar(value="one")
for txt, val in [("One Way", "one"), ("Round Trip", "round"), ("Multi City", "multi")]:
    ttk.Radiobutton(radio_frame, text=txt, value=val, variable=trip_var).pack(side="left", padx=5)

form.grid_columnconfigure((0, 1, 2, 3), weight=1)

f_from, e_from = field(form, "From", "Tokyo, Japan")
f_from.grid(row=1, column=0, padx=10, pady=5)
f_to, e_to = field(form, "To", "Berlin, Germany")
f_to.grid(row=1, column=1, padx=10, pady=5)
f_dep, e_dep = field(form, "Departure", "Oct 11, 2025")
f_dep.grid(row=1, column=2, padx=10, pady=5)
f_ret, e_ret = field(form, "Return", "Dec 15, 2025")
f_ret.grid(row=1, column=3, padx=10, pady=5)

tk.Button(form, text="Search", bg=ACCENT, fg="white",
          bd=0, padx=18, pady=10,
          font=("Segoe UI", 10, "bold")).grid(row=1, column=4, padx=15, pady=5)

# ---------- SECTION UTILITAIRE ----------
def section_title(parent, title, subtitle):
    tk.Label(parent, text=title, bg=BG,
             fg=TEXT_DARK, font=("Segoe UI", 18, "bold")).pack(pady=(30, 5))
    tk.Label(parent, text=subtitle, bg=BG,
             fg="#888", font=("Segoe UI", 10)).pack()

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=40, pady=(0, 30))

# ----- TOP FLIGHT DEALS -----
section_title(
    main,
    "TOP FLIGHT DEALS",
    "Discover top flight deals for elite travel experiences at unprecedented prices."
)

deals = tk.Frame(main, bg=BG)
deals.pack(fill="x", pady=10)

def big_card(parent, title, desc):
    c = tk.Frame(parent, bg=CARD_BG)
    c.pack(side="left", padx=10, expand=True, fill="both")
    img = tk.Frame(c, bg="#d0e5ff", height=110)
    img.pack(fill="x")
    img.pack_propagate(False)
    tk.Label(img, text="IMAGE", bg="#d0e5ff",
             fg="#335", font=("Segoe UI", 9, "bold")).place(relx=0.5, rely=0.5, anchor="center")
    body = tk.Frame(c, bg=CARD_BG)
    body.pack(fill="both", padx=10, pady=8)
    tk.Label(body, text=title, bg=CARD_BG,
             fg=TEXT_DARK, font=("Segoe UI", 11, "bold")).pack(anchor="w")
    tk.Label(body, text=desc, bg=CARD_BG,
             fg="#777", font=("Segoe UI", 9), wraplength=200, justify="left").pack(anchor="w", pady=(4, 0))

big_card(deals, "Luxury Travel and Airlines",
         "Experience comfort and exclusivity for discerning travellers.")
big_card(deals, "Hotel Bookings", "Find top hotels for your stay.")
big_card(deals, "Book Domestic", "Great deals on domestic flights.")

# ----- MOST POPULAR AIRLINES -----
section_title(
    main,
    "MOST POPULAR AIRLINES",
    "Top airlines offering excellent service and memorable travel experiences."
)

airline_row = tk.Frame(main, bg=BG)
airline_row.pack(fill="x", pady=10)

def small_card(parent, title):
    c = tk.Frame(parent, bg=CARD_BG, width=160)
    c.pack(side="left", padx=10, expand=True, fill="both")
    img = tk.Frame(c, bg="#d0e5ff", height=90)
    img.pack(fill="x")
    img.pack_propagate(False)
    tk.Label(img, text="IMG", bg="#d0e5ff",
             fg="#335", font=("Segoe UI", 9, "bold")).place(relx=0.5, rely=0.5, anchor="center")
    tk.Label(c, text=title, bg=CARD_BG,
             fg=TEXT_DARK, font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=8, pady=6)

for name in ["Turkish Airlines", "Emirates", "Qatar Airways"]:
    small_card(airline_row, name)

# ----- BOOK YOUR HOTEL -----
section_title(
    main,
    "BOOK YOUR HOTEL",
    "Find the perfect stay with top-rated hotels around the world."
)

hotel_row = tk.Frame(main, bg=BG)
hotel_row.pack(fill="x", pady=10)

def hotel_card(parent, title):
    c = tk.Frame(parent, bg=CARD_BG)
    c.pack(side="left", padx=10, expand=True, fill="both")
    img = tk.Frame(c, bg="#d0e5ff", height=130)
    img.pack(fill="x")
    img.pack_propagate(False)
    tk.Label(img, text="HOTEL IMAGE", bg="#d0e5ff",
             fg="#335", font=("Segoe UI", 9, "bold")).place(relx=0.5, rely=0.5, anchor="center")
    tk.Label(c, text=title, bg=CARD_BG,
             fg=TEXT_DARK, font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=8, pady=6)
    tk.Button(c, text="Book Now", bg="black", fg="white",
              bd=0, padx=14, pady=6,
              font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=8, pady=(0, 10))

for h in ["Moxy NYC Downtown", "Hotel Tropical Daisy", "Seaside Resort"]:
    hotel_card(hotel_row, h)

root.mainloop()
