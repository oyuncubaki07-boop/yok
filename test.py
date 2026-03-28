import cv2

print("1. Kameraya bağlanılıyor...")
# Eğer Windows kullanıyorsanız ve kamera donuyorsa CAP_DSHOW hayat kurtarır
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) 

if not cap.isOpened():
    print("❌ HATA: Kamera bulunamadı veya başka bir uygulama tarafından kullanılıyor!")
else:
    print("2. Kameraya bağlanıldı, fotoğraf çekiliyor...")
    ret, frame = cap.read()
    if ret:
        cv2.imwrite("test_foto.jpg", frame)
        print("✅ BAŞARILI: 'test_foto.jpg' adıyla klasöre kaydedildi!")
    else:
        print("❌ HATA: Kamera açıldı ama görüntü simsiyah/alınamadı!")
        
cap.release()
print("3. Test bitti.")