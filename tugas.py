import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import math

class Kendaraan:
    def __init__(self, plat, jenis):
        self.plat = plat
        self.jenis = jenis
        self.waktu_masuk = datetime.now()

    def hitung_biaya(self):
        durasi = datetime.now() - self.waktu_masuk
        jam = max(1, math.ceil(durasi.total_seconds() / 3600))

        if self.jenis == "Motor":
            tarif = 2000
        else:
            tarif = 5000

        return jam * tarif


class SistemParkir:
    def __init__(self):
        self.daftar_kendaraan = {}
        self.kapasitas = 20

    def kendaraan_masuk(self, plat, jenis):
        if not plat:
            return "Nomor polisi harus diisi!"

        if plat in self.daftar_kendaraan:
            return "Kendaraan sudah terdaftar!"

        if len(self.daftar_kendaraan) >= self.kapasitas:
            return "Parkiran sudah penuh!"

        kendaraan = Kendaraan(plat, jenis)
        self.daftar_kendaraan[plat] = kendaraan

        return "Kendaraan berhasil masuk!"

    def kendaraan_keluar(self, plat):
        if plat not in self.daftar_kendaraan:
            return "Kendaraan tidak ditemukan!", 0

        kendaraan = self.daftar_kendaraan[plat]
        biaya = kendaraan.hitung_biaya()

        del self.daftar_kendaraan[plat]

        return "Kendaraan berhasil keluar!", biaya


class AplikasiParkir:
    def __init__(self, root):
        self.sistem = SistemParkir()
        self.root = root

        self.root.title("Sistem Manajemen Parkir")
        self.root.geometry("700x550")
        self.root.configure(bg="#f0f4f8")
        self.root.resizable(False, False)

        self.buat_gui()

    def buat_gui(self):
        tk.Label(
            self.root,
            text="SISTEM MANAJEMEN PARKIR KELOMPOK 34 SHIFT 5",
            font=("Arial", 17, "bold"),
            bg="#1565c0",
            fg="white",
            pady=12
        ).pack(fill="x")

        # Informasi kapasitas
        self.info = tk.Label(
            self.root,
            text="",
            font=("Arial", 11, "bold"),
            bg="#f0f4f8",
            fg="#1565c0"
        )
        self.info.pack(pady=12)

        frame = tk.Frame(self.root, bg="#f0f4f8")
        frame.pack(pady=5)

        tk.Label(
            frame, text="Nomor Polisi:",
            bg="#f0f4f8", font=("Arial", 10)
        ).grid(row=0, column=0, padx=10, pady=8)

        self.plat = tk.Entry(frame, width=25)
        self.plat.grid(row=0, column=1, padx=10)

        tk.Label(
            frame, text="Jenis Kendaraan:",
            bg="#f0f4f8", font=("Arial", 10)
        ).grid(row=1, column=0, padx=10, pady=8)

        self.jenis = ttk.Combobox(
            frame,
            values=["Motor", "Mobil"],
            state="readonly",
            width=22
        )
        self.jenis.grid(row=1, column=1, padx=10)
        self.jenis.set("Motor")

        tk.Button(
            frame,
            text="Kendaraan Masuk",
            command=self.masuk,
            bg="#2196f3",
            fg="white",
            width=18
        ).grid(row=2, column=0, pady=12)

        tk.Button(
            frame,
            text="Kendaraan Keluar",
            command=self.keluar,
            bg="#f44336",
            fg="white",
            width=18
        ).grid(row=2, column=1, pady=12)

        tk.Label(
            self.root,
            text="DAFTAR KENDARAAN PARKIR",
            font=("Arial", 12, "bold"),
            bg="#f0f4f8"
        ).pack(pady=8)

        self.tabel = ttk.Treeview(
            self.root,
            columns=("Plat", "Jenis", "Waktu"),
            show="headings",
            height=10
        )

        self.tabel.heading("Plat", text="Nomor Polisi")
        self.tabel.heading("Jenis", text="Jenis Kendaraan")
        self.tabel.heading("Waktu", text="Waktu Masuk")

        self.tabel.column("Plat", width=180, anchor="center")
        self.tabel.column("Jenis", width=180, anchor="center")
        self.tabel.column("Waktu", width=180, anchor="center")

        self.tabel.pack(padx=20, fill="x")

        tk.Label(
            self.root,
            text="Tarif: Motor Rp2.000/jam | Mobil Rp5.000/jam",
            font=("Arial", 10),
            bg="#f0f4f8"
        ).pack(pady=12)

        self.refresh()

    def masuk(self):
        plat = self.plat.get().strip().upper()
        jenis = self.jenis.get()

        hasil = self.sistem.kendaraan_masuk(plat, jenis)

        messagebox.showinfo("Informasi", hasil)

        if hasil == "Kendaraan berhasil masuk!":
            self.plat.delete(0, tk.END)
            self.refresh()

    def keluar(self):
        pilihan = self.tabel.selection()

        if not pilihan:
            messagebox.showwarning(
                "Peringatan",
                "Pilih kendaraan yang akan keluar!"
            )
            return

        plat = self.tabel.item(
            pilihan[0], "values"
        )[0]

        hasil, biaya = self.sistem.kendaraan_keluar(plat)

        if biaya > 0:
            messagebox.showinfo(
                "Pembayaran",
                f"{hasil}\n"
                f"Nomor Polisi: {plat}\n"
                f"Total Biaya: Rp{biaya:,}"
            )
        else:
            messagebox.showinfo("Informasi", hasil)

        self.refresh()


    def refresh(self):
        self.tabel.delete(*self.tabel.get_children())

        for plat, kendaraan in self.sistem.daftar_kendaraan.items():
            self.tabel.insert(
                "",
                "end",
                values=(
                    plat,
                    kendaraan.jenis,
                    kendaraan.waktu_masuk.strftime("%H:%M:%S")
                )
            )

        terisi = len(self.sistem.daftar_kendaraan)
        tersedia = self.sistem.kapasitas - terisi

        self.info.config(
            text=f"Slot Terisi: {terisi} | Slot Tersedia: {tersedia}"
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiParkir(root)
    root.mainloop()
