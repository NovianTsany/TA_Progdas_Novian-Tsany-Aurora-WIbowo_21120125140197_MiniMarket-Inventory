import tkinter as tk
from tkinter import messagebox
from inventory import Inventory, Item, PromoItem

LARGE_FONT = ("Segoe UI", 12)
TITLE_FONT = ("Segoe UI", 16, "bold")

class InventoryGUI:
    def __init__(self, root, inventory: Inventory):
        self.root = root
        self.inv = inventory

        root.title("MiniMarket - Dashboard")
        root.geometry("800x520")
        root.configure(bg="#f4f7fb")

        self.sidebar = tk.Frame(root, bg="#1e3a8a", width=180)
        self.sidebar.pack(side="left", fill="y")

        tk.Label(self.sidebar, text="MiniMarket", bg="#1e3a8a", fg="white",
                 font=("Segoe UI", 14, "bold")).pack(pady=18)

        btn_opt = {"bg":"#2b59b7", "fg":"white", "relief":"flat", "font":("Segoe UI",10)}
        tk.Button(self.sidebar, text="Tambah Barang", command=self.page_add, **btn_opt).pack(fill="x", padx=12, pady=6)
        tk.Button(self.sidebar, text="Data Barang", command=self.page_list, **btn_opt).pack(fill="x", padx=12, pady=6)
        tk.Button(self.sidebar, text="Total Nilai", command=self.page_total, **btn_opt).pack(fill="x", padx=12, pady=6)

        self.main = tk.Frame(root, bg="white")
        self.main.pack(side="right", fill="both", expand=True)


    def clear_main(self):
        for w in self.main.winfo_children():
            w.destroy()

    def page_add(self):
        self.clear_main()
        tk.Label(self.main, text="Tambah / Update Barang", font=TITLE_FONT, bg="white").pack(pady=12)

        frm = tk.Frame(self.main, bg="white")
        frm.pack(pady=8, padx=12, anchor="n")

        tk.Label(frm, text="Nama", bg="white", font=LARGE_FONT).grid(row=0, column=0, sticky="w", pady=6)
        self.e_name = tk.Entry(frm, width=40, font=LARGE_FONT)
        self.e_name.grid(row=0, column=1, pady=6)

        tk.Label(frm, text="Harga", bg="white", font=LARGE_FONT).grid(row=1, column=0, sticky="w", pady=6)
        self.e_price = tk.Entry(frm, width=40, font=LARGE_FONT)
        self.e_price.grid(row=1, column=1, pady=6)

        tk.Label(frm, text="Stok", bg="white", font=LARGE_FONT).grid(row=2, column=0, sticky="w", pady=6)
        self.e_stock = tk.Entry(frm, width=40, font=LARGE_FONT)
        self.e_stock.grid(row=2, column=1, pady=6)

        tk.Label(frm, text="Diskon (%) - optional", bg="white", font=LARGE_FONT).grid(row=3, column=0, sticky="w", pady=6)
        self.e_discount = tk.Entry(frm, width=40, font=LARGE_FONT)
        self.e_discount.grid(row=3, column=1, pady=6)

        tk.Button(self.main, text="Simpan", bg="#1e3a8a", fg="white", font=LARGE_FONT,
                  command=self.save_item).pack(pady=10, ipadx=8, ipady=4)

    def save_item(self):
        name = self.e_name.get().strip()
        price = self.e_price.get().strip()
        stock = self.e_stock.get().strip()
        discount = self.e_discount.get().strip()

        # pengkondisian (validasi)
        if not name or not price or not stock:
            return messagebox.showwarning("Peringatan", "Nama, harga, dan stok wajib diisi.")

        try:
            price_v = float(price)
            stock_v = int(stock)
        except ValueError:
            return messagebox.showerror("Error", "Harga harus angka dan stok harus bilangan bulat.")

        disc_v = None
        if discount:
            try:
                disc_v = float(discount)
            except ValueError:
                return messagebox.showerror("Error", "Diskon harus angka (contoh: 10 atau 15.5).")

        mode = self.inv.add_item(name, price_v, stock_v, disc_v)
        message = "Stok diperbarui." if mode == "update" else "Barang ditambahkan."
        messagebox.showinfo("Info", message)

        self.e_name.delete(0, "end")
        self.e_price.delete(0, "end")
        self.e_stock.delete(0, "end")
        self.e_discount.delete(0, "end")

    def page_list(self):
        self.clear_main()
        tk.Label(self.main, text="Daftar Barang", font=TITLE_FONT, bg="white").pack(pady=12)

        txt = tk.Text(self.main, width=78, height=14, font=("Segoe UI", 11), bd=1, relief="solid")
        txt.pack(padx=10, pady=6)

        items = self.inv.list_items()   
        if not items:
            txt.insert("end", "Belum ada barang.\n")
        else:
            for it in items:
                if isinstance(it, PromoItem):
                    line = f"{it.name} | Harga akhir: Rp{it.final_price():.0f} | Stok: {it.stock} | Nilai: Rp{it.value():.0f}\n"
                else:
                    line = f"{it.name} | Harga: Rp{it.price:.0f} | Stok: {it.stock} | Nilai: Rp{it.value():.0f}\n"
                txt.insert("end", line)

        frm = tk.Frame(self.main, bg="white")
        frm.pack(pady=8)

        tk.Label(frm, text="Nama (hapus / kurangi):", bg="white", font=LARGE_FONT).grid(row=0, column=0, sticky="w", padx=4)
        self.e_target = tk.Entry(frm, width=30, font=LARGE_FONT)
        self.e_target.grid(row=0, column=1, padx=6)

        tk.Label(frm, text="Jumlah (untuk kurangi):", bg="white", font=LARGE_FONT).grid(row=1, column=0, sticky="w", padx=4, pady=6)
        self.e_reduce = tk.Entry(frm, width=15, font=LARGE_FONT)
        self.e_reduce.grid(row=1, column=1, sticky="w", padx=6, pady=6)

        tk.Button(frm, text="Kurangi Stok", bg="#d97706", fg="white", font=LARGE_FONT, command=self.do_reduce).grid(row=2, column=0, pady=8, padx=4)
        tk.Button(frm, text="Hapus Barang", bg="#dc2626", fg="white", font=LARGE_FONT, command=self.do_remove).grid(row=2, column=1, pady=8, padx=4)

    def do_reduce(self):
        name = self.e_target.get().strip()
        amt = self.e_reduce.get().strip()
        if not name or not amt:
            return messagebox.showwarning("Peringatan", "Isi nama dan jumlah yang ingin dikurangi.")
        try:
            amt_v = int(amt)
        except ValueError:
            return messagebox.showerror("Error", "Jumlah harus bilangan bulat.")
        res = self.inv.reduce_stock(name, amt_v)
        if res == "ok":
            messagebox.showinfo("Info", f"Stok '{name}' dikurangi {amt_v}.")
            self.page_list()
        elif res == "not_enough":
            messagebox.showerror("Error", "Stok tidak cukup.")
        elif res == "not_found":
            messagebox.showerror("Error", "Barang tidak ditemukan.")
        else:
            messagebox.showerror("Error", "Jumlah tidak valid.")

    def do_remove(self):
        name = self.e_target.get().strip()
        if not name:
            return messagebox.showwarning("Peringatan", "Masukkan nama barang yang ingin dihapus.")
        ok = self.inv.remove_item(name)
        if ok:
            messagebox.showinfo("Info", f"Barang '{name}' dihapus.")
            self.page_list()
        else:
            messagebox.showerror("Error", "Barang tidak ditemukan.")

    def page_total(self):
        self.clear_main()
        tk.Label(self.main, text="Total Nilai Stok", font=TITLE_FONT, bg="white").pack(pady=12)
        total = self.inv.total_value()
        tk.Label(self.main, text=f"Rp {total:,.0f}", font=("Segoe UI", 20, "bold"), bg="white", fg="#1e3a8a").pack(pady=10)
