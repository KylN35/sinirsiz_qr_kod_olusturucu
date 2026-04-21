import qrcode

# Karekoda eklenecek LİNK (Kendi sitenin tam adresini yaz)
link = "KylN.pythonanywhere.com/sampuan" 

# Karekodu oluştur
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H, # Yüksek kalite (Hasar görse bile okunur)
    box_size=15, # Piksel boyutu (Baskı için yüksek tuttum)
    border=4,
)
qr.add_data(link)
qr.make(fit=True)

# Görseli kaydet
img = qr.make_image(fill_color="black", back_color="white")
img.save("sampuan_kalici_qr.png")

print("Sınırsız karekod başarıyla oluşturuldu!")