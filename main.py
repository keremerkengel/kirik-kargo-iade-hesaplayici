import tkinter as tk
from tkinter import messagebox

def hesapla():
    try:
        toplam_tutar = float(entry_toplam_tutar.get().replace(',', '.'))
        toplam_adet = int(entry_toplam_adet.get())
        kirik_adet = int(entry_kirik_adet.get())
        kdv_orani = float(entry_kdv_orani.get().replace(',', '.'))

        kdvli_tutar = toplam_tutar * (1 + kdv_orani / 100)
        birim_fiyat = kdvli_tutar / toplam_adet
        iade_tutari = birim_fiyat * kirik_adet

        sonuc_text = (
            f"KDV Dahil Tutar ({kdv_orani:.2f}%): {kdvli_tutar:,.2f} TL\n"
            f"Birim Fiyat: {birim_fiyat:,.2f} TL\n"
            f"Talep Edilen İade Tutarı: {iade_tutari:,.2f} TL"
        )
        label_sonuc.config(text=sonuc_text)

    except ValueError:
        messagebox.showerror("Hata", "Lütfen tüm alanlara geçerli sayılar giriniz.")

# Arayüz
root = tk.Tk() 
root.title("Kırık Kargo İade Hesaplayıcı")
root.geometry("400x350")
root.resizable(False, False)

tk.Label(root, text="Toplam Tutar (KDV'siz):").pack(pady=5)
entry_toplam_tutar = tk.Entry(root)
entry_toplam_tutar.pack()

tk.Label(root, text="Toplam Ürün Adedi:").pack(pady=5)
entry_toplam_adet = tk.Entry(root)
entry_toplam_adet.pack()

tk.Label(root, text="Kırık Ürün Sayısı:").pack(pady=5)
entry_kirik_adet = tk.Entry(root)
entry_kirik_adet.pack()

tk.Label(root, text="KDV Oranı (%):").pack(pady=5)
entry_kdv_orani = tk.Entry(root)
entry_kdv_orani.insert(0, "10")  # Varsayılan değer
entry_kdv_orani.pack()

tk.Button(root, text="HESAPLA", command=hesapla).pack(pady=10)

label_sonuc = tk.Label(root, text="", fg="blue", font=("Arial", 10), justify="left")
label_sonuc.pack(pady=10)

root.mainloop()