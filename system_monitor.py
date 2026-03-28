import tkinter as tk
from tkinter import font as tkfont
import psutil
import threading
import time

class SystemHud(threading.Thread):
    def __init__(self):
        super().__init__()
        self.psutil_check = psutil.cpu_percent() # İlk Cpu çekimi
        self.root = None
        self.cpu_label = None
        self.ram_label = None
        self.bat_label = None
        self._stop_event = threading.Event()

    def run(self):
        self.root = tk.Tk()
        # Pencere başlığını ve şeklini ayarla
        self.root.title("J.A.R.V.I.S. SYSTEM MONITOR")
        self.root.geometry("400x250+50+50") # Boyut x Yükseklik + Sol + Üst
        self.root.attributes("-topmost", True) # Her zaman en üstte kal
        self.root.overrideredirect(True) # Kenarlıkları kaldır (fütüristik görünüm)
        
        # Fütüristik tema: Koyu mavi arka plan, Cyan metin
        bg_color = "#001a33" # Çok koyu mavi
        fg_color = "#00e6e6" # Glowing Cyan
        self.root.configure(bg=bg_color)
        
        # Font Ayarları
        title_font = tkfont.Font(family="Courier", size=14, weight="bold")
        data_font = tkfont.Font(family="Courier", size=11, weight="normal")

        # Başlık Etiketi
        title_label = tk.Label(self.root, text="SYSTEM DIAGNOSTICS - MARK XXX", font=title_font, bg=bg_color, fg=fg_color)
        title_label.pack(pady=15)

        # CPU Etiketi
        self.cpu_label = tk.Label(self.root, text="CPU: [TARANIYOR]%", font=data_font, bg=bg_color, fg=fg_color)
        self.cpu_label.pack(anchor="w", padx=20, pady=5)

        # RAM Etiketi
        self.ram_label = tk.Label(self.root, text="RAM: [TARANIYOR]%", font=data_font, bg=bg_color, fg=fg_color)
        self.ram_label.pack(anchor="w", padx=20, pady=5)

        # Batarya Etiketi
        self.bat_label = tk.Label(self.root, text="BATTERY: [TARANIYOR]%", font=data_font, bg=bg_color, fg=fg_color)
        self.bat_label.pack(anchor="w", padx=20, pady=5)

        # Alt Bilgi
        footer_label = tk.Label(self.root, text="Status: Optimal", font=data_font, bg=bg_color, fg=fg_color)
        footer_label.pack(pady=20)

        # Güncelleme fonksiyonunu başlat (1 saniyede bir)
        self.update_stats()
        
        # Pencereyi 5 saniye sonra otomatik kapat
        self.root.after(5000, self.close_window)
        
        self.root.mainloop()

    def update_stats(self):
        """CPU, RAM ve Batarya verilerini her saniye yeniler."""
        if not self.root: return
        
        try:
            # Cpu çekimi biraz bekleyerek daha doğru olur, bu yüzden class'ta saklıyoruz
            cpu = psutil.cpu_percent()
            ram = psutil.virtual_memory().percent
            
            self.cpu_label.config(text=f"CPU LOAD: {cpu}%")
            self.ram_label.config(text=f"MEMORY UTIL: {ram}%")
            
            battery = psutil.sensors_battery()
            if battery:
                plugged = "FIŞE TAKILI" if battery.power_plugged else "PILDE"
                self.bat_label.config(text=f"PWR_STAT: {battery.percent}% [{plugged}]")
            else:
                self.bat_label.config(text="PWR_STAT: Bilinmiyor")
                
            # 1000ms (1 saniye) sonra tekrar çağır
            self.root.after(1000, self.update_stats)
            
        except Exception as e:
            print(f"HUD Güncelleme Hatası: {e}")

    def close_window(self):
        """Pencereyi kapatır."""
        if self.root:
            self.root.destroy()
            self.root = None

def system_status(parameters=None, speak=None, player=None):
    """J.A.R.V.I.S.'in sistem verilerini sesli analiz ederken HUD ekranını açar."""
    print("[VİZYON] Sistem Teşhis HUD (Kask İçi Ekran) başlatılıyor...")
    
    try:
        # Önce verileri seslendirme için topla
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        battery = psutil.sensors_battery()
        
        # Seslendirme Metni
        rapor = f"Sistem durumu stabil efendim. İşlemci kullanımı yüzde {cpu}, bellek kullanımı ise yüzde {ram} seviyesinde."
        if battery:
            plugged = "fişe takılı" if battery.power_plugged else "pilde çalışıyor"
            rapor += f" Batarya yüzde {battery.percent} dolu ve sistem şu an {plugged}."
        
        # 🚨 GÖRSEL HUD PENCERESİNİ AÇ (Ayrı Thread'de, Non-Blocking)
        hud = SystemHud()
        hud.start() # start(), run()'ı ayrı thread'de çalıştırır
        
        # Jarvis'in sonucu seslendirmesini sağla (Window Thread'i bloke etmeden)
        if speak:
            speak(rapor)
            
        return rapor
        
    except Exception as e:
        return f"Sistem verilerine erişirken bir sorun oluştu efendim: {str(e)}"