Markdown
# Sınırsız QR Kod Oluşturucu

Bu Python projesi, herhangi bir web sitesi veya metin için yüksek kaliteli ve özelleştirilebilir QR kodlar oluşturmanızı sağlar. Standart QR kod servislerinin aksine, bu kodlar tamamen ücretsizdir ve herhangi bir tarama sınırı yoktur.

## Özellikler

- **Hata Düzeltme (Error Correction):** `ERROR_CORRECT_H` seviyesi sayesinde QR kod %30'a kadar hasar görse veya üzeri kirlense bile okunmaya devam eder.
- **Baskı Kalitesi:** Yüksek piksel boyutu (`box_size=15`) sayesinde çıktı alındığında net görünür.
- **Sınırsız Kullanım:** Herhangi bir abonelik veya süre sınırı gerektirmez.

## Kurulum

Projeyi çalıştırmak için sisteminizde Python yüklü olmalıdır. Ardından gerekli kütüphaneyi şu komutla yükleyebilirsiniz:

```bash
pip install qrcode[pil]
Kullanım
app.py (veya dosya adınız neyse) dosyasını açın.

link = "example.com" kısmına kendi web sitenizi veya içeriğinizi yazın.

Dosyayı çalıştırın:

Bash
python app.py
İşlem tamamlandığında dizinde sampuan_kalici_qr.png adında bir görsel oluşacaktır.

Teknik Detaylar
Kütüphane: qrcode

Dil: Python

Format: PNG

Bu proje Arda Aktaş tarafından geliştirilmiştir.
