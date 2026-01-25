from tkinter import *
from tkinter import messagebox, scrolledtext, ttk

# --- DATA MENU ---
menu_dict = {
    "FY": ("Fuyonghai", 45000), "CC": ("Capcai", 30000),
    "KW": ("Kwetiau", 50000), "BM": ("Bakmie", 22500),
    "BK": ("Bakkie", 25000), "CB": ("Chobak", 16000),
    "HB": ("Hongbak", 45000), "GH": ("Gohyong", 25000),
    "NH": ("Nasi Hainan", 40000), "ST": ("Sapo Tahu", 35000),
    "BP": ("Bak Pao", 5000), "LP": ("Lumpia", 5000),
    "CK": ("Cakwe", 2500), "KB": ("Kue Bulan", 80000),
    "TH": ("Tanghulu", 7500), "MC": ("Mochi", 6000),
    "XL": ("Ximilu", 30000), "BW": ("Bola Wijen", 12000),
    "AM": ("Air Mineral", 5000), "LN": ("Lemonade", 19000),
    "SK": ("Susu Kedelai", 25000), "EC": ("Es Cincau", 22000),
    "ET": ("Es Teh", 10000), "BR": ("Beer", 100000),
    "WN": ("Wine", 500000)
}

total_harga = 0

def tambah_pesanan():
    global total_harga
    kode = entry_kode.get().upper().strip()
    jumlah_str = entry_jumlah.get().strip()

    if not kode or not jumlah_str:
        messagebox.showwarning("Input Kosong", "Isi kode menu dan jumlah!")
        return

    if kode not in menu_dict:
        messagebox.showerror("Error", "Kode menu tidak ditemukan!")
        return

    try:
        jumlah = int(jumlah_str)
    except:
        messagebox.showerror("Error", "Jumlah harus angka!")
        return

    nama, harga = menu_dict[kode]
    subtotal = harga * jumlah
    total_harga += subtotal

    txt_struk.insert(END, f"{nama} x{jumlah} = Rp{subtotal:,}\n")
    lbl_total.config(text=f"TOTAL : Rp{total_harga:,}")

    entry_kode.delete(0, END)
    entry_jumlah.delete(0, END)


# --- WINDOW ---
root = Tk()
root.title("Kasir Digital - Chinese Food")
root.geometry("900x550")
root.configure(bg="#420303")


# --- HEADER ---
from PIL import Image, ImageTk

header = Frame(root, bg="#420303")
header.pack(pady=10)

img = Image.open("Dragon.png")
img = img.resize((180, 120))
logo = ImageTk.PhotoImage(img)

Label(header, image=logo, bg="#420303").pack()
header.logo = logo
Label(header, text="RESTAURANT GOLDEN LYN",
      bg="#420303", fg="gold", font=("Arial", 22, "bold")).pack()

main_frame = Frame(root, bg="#420303")
main_frame.pack(fill=BOTH, expand=True, padx=10)


# --- KIRI ---
left = Frame(main_frame, bg="#8B0000", padx=10, pady=10)
left.pack(side=LEFT, fill=BOTH, expand=True)

Label(left, text="KODE MENU", bg="#8B0000", fg="white").pack(anchor=W)
entry_kode = Entry(left)
entry_kode.pack(fill=X, pady=5)

Label(left, text="JUMLAH BELI", bg="#8B0000", fg="white").pack(anchor=W)
entry_jumlah = Entry(left)
entry_jumlah.pack(fill=X, pady=5)

Button(left, text="TAMBAH PESANAN", bg="orange",
       command=tambah_pesanan).pack(fill=X, pady=10)

Label(left, text="STRUK PEMBAYARAN", bg="#8B0000", fg="white").pack(anchor=W)

txt_struk = scrolledtext.ScrolledText(left, height=15)
txt_struk.pack(fill=BOTH, expand=True)

lbl_total = Label(left, text="TOTAL : Rp0", bg="#8B0000",
                  fg="yellow", font=("Arial", 12, "bold"))
lbl_total.pack(pady=5)


# --- KANAN ---
right = Frame(main_frame, bg="#8B0000", padx=10, pady=10)
right.pack(side=RIGHT, fill=BOTH, expand=True)

Label(right, text="DAFTAR MENU ALA CHEF LYNERRA",
      bg="#8B0000", fg="white", font=("Arial", 12, "bold")).pack()

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="#FFF8DC", fieldbackground="#FFF8DC", foreground="black", font=("Arial", 10))
style.configure("Treeview.Heading", background="#FFD700", foreground="#8B0000", font=("Arial", 10, "bold"))

tree_frame = Frame(right, bg="#8B0000")
tree_frame.pack(fill=BOTH, expand=True)

tree = ttk.Treeview(tree_frame, columns=("Kode", "Nama Menu", "Harga"), show="headings", height=20)
tree.heading("Kode", text="KODE")
tree.heading("Nama Menu", text="NAMA MENU")
tree.heading("Harga", text="HARGA (Rp)")

tree.column("Kode", width=60, anchor=CENTER)
tree.column("Nama Menu", width=180, anchor=W)
tree.column("Harga", width=100, anchor=E)

# Masukkan data menu ke dalam tabel
for k, v in menu_dict.items():
    tree.insert("", END, values=(k, v[0], f"{v[1]:,}"))

# Scrollbar untuk tabel menu
scrollbar_menu = ttk.Scrollbar(tree_frame, orient=VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar_menu.set)
tree.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar_menu.pack(side=RIGHT, fill=Y)

# Footer
Label(root, text= "Kualitas Rasa Adalah Prioritas Kami", bg="#8B0000", fg="#FFD700", font=("Arial", 9)).pack(side=BOTTOM, pady=10)

root.mainloop()
