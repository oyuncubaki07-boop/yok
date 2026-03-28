import os
import time
import pyautogui
import pyperclip
import urllib.parse

def share_location(parameters=None, player=None, root=None):
    params = parameters or {}
    # Eğer isim belirtmezsen, varsayılan olarak "Aslan oğlum"a atar. 
    # Ama "Ahmet'e konum at" dersen Ahmet'i bulur.
    contact_name = params.get("contact_name", "Aslan oğlum")
    
    # Ana Üssün Koordinatları
    home_address = "Konya Karatay"
    
    # Adresi tıklanabilir bir Google Haritalar linkine çeviriyoruz (Çok daha havalı)
    maps_link = f"https://www.google.com/maps/search/?api=1&query={urllib.parse.quote(home_address)}"
    
    message = f"📍 J.A.R.V.I.S. PROTOKOLÜ: Patronun Ana Üs Koordinatları\n\nAdres: {home_address}\nHarita: {maps_link}"
    
    try:
        if player: player.write_log(f"SYS: 📱 WhatsApp üzerinden {contact_name} hedefine konum iletiliyor...")
        
        # WhatsApp Desktop'ı aç
        os.system("start whatsapp:")
        time.sleep(5) 
        
        # Arama çubuğuna git
        pyautogui.hotkey('ctrl', 'f')
        time.sleep(1)
        
        # Kişinin adını yaz
        pyperclip.copy(contact_name)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(2)
        
        # Kişiyi seç
        pyautogui.press('down')
        pyautogui.press('enter')
        time.sleep(1)
        
        # Konumu ve mesajı yapıştırıp gönder
        pyperclip.copy(message)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        pyautogui.press('enter')
        
        if player: player.write_log(f"SYS: ✅ Ana üs konumu {contact_name} kişisine başarıyla gönderildi.")
        
        # WhatsApp'ı aşağı indir
        pyautogui.hotkey('win', 'down')
        
        return f"Ana üssümüzün koordinatları {contact_name} kişisine WhatsApp üzerinden iletildi patron."
        
    except Exception as e:
        if player: player.write_log(f"SYS: ❌ Konum gönderim hatası: {e}")
        return "Konum gönderilirken WhatsApp protokolünde bir hata oluştu."