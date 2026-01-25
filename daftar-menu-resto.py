from tkinter import *
from tkinter import messagebox


class Daftar_Menu:
    def __init__(self, nama, harga, jumlah, diskon, ppn, total):
        self.nama = nama
        self.harga = harga
        self.jumlah = jumlah
        self.diskon = diskon
        self.ppn = ppn
        self.total = total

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


def tambah_pesanan():
    kode = entry_kode.get().upper()
    try:
        jumlah = int(entry_jumlah.get())
    except ValueError:
        messagebox.showerror("Error", "Jumlah harus berupa angka!")
        return

    if kode in menu_dict:
        nama, harga = menu_dict[kode]
        
        total_harga = harga * jumlah

        if total_harga >= 1000000: diskon = 0.3
        elif total_harga >= 700000: diskon = 0.2
        elif total_harga >= 500000: diskon = 0.1
        elif total_harga >= 100000: diskon = 0.05
        else: diskon = 0

        subtotal = total_harga - (total_harga * diskon)
        ppn = subtotal * 0.1
        total_bayar = subtotal + ppn

        hasil = f"Nama: {nama}\n"
        hasil += f"Harga: Rp{harga:,}\n"
        hasil += f"Jumlah: {jumlah}\n"
        hasil += f"Diskon: {diskon*100}%\n"
        hasil += f"PPN: Rp{ppn:,}\n"
        hasil += f"Total: Rp{total_bayar:,}\n"
        hasil += "-"*30 + "\n"
        
        text_output.insert(END, hasil)
        
        entry_kode.delete(0, END)
        entry_jumlah.delete(0, END)
    else:
        messagebox.showwarning("Peringatan", "Kode Menu tidak ditemukan!")

layar = Tk()
layar.title("Kasir Chinese Food")
layar.geometry("1000x1080")
layar.config(background="#0c0a46")

Label(layar, text="=== FORM PESANAN ===", bg="#0c0a46", fg="gold", font=("Times New Roman", 20, "bold")).pack(pady=10)

Label(layar, text="Kode Menu (Contoh: FY, CC, WN):", bg="#0c0a46", fg="white", font=("Times New Roman", 14, "bold"), justify="center").pack()
entry_kode = Text(layar, height=1, width=25)
entry_kode = Entry(layar, justify="center")
entry_kode.pack(pady=20)

Label(layar, text="Jumlah Beli:", bg="#0c0a46", fg="white", font=("Times New Roman", 14, "bold"), justify="center").pack()
entry_jumlah = Text(layar, height=1, width=20)
entry_jumlah = Entry(layar, justify="center")
entry_jumlah.pack(pady=20)

Button(
    layar,
    text="TAMBAH PESANAN",
    bg="gold",
    command=tambah_pesanan,
    justify="center",
    font=("Times New Roman", 15, "bold")                                                                                
).pack(pady=20)

Label(layar, text="Struk Belanja:", bg="#0c0a46", fg="white", font=("Times New Roman", 14, "bold")).pack()
text_output = Text(layar, height=20, width=90)
text_output.pack(pady=10)

layar.mainloop()