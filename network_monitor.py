import subprocess
import tkinter as tk
import winsound
import platform

def check_network(parameters=None, player=None, root=None):
    try:
        if player: player.write_log("SYS: 🌐 Ağ durum analizi yapılıyor...")
        
        # Platform bağımsız ping ayarı
        param = '-n' if platform.system().lower() == 'windows' else '-c'
        command = ['ping', param, '1', '8.8.8.8']
        
        # Arka planda siyah CMD (Console) ekranı fırlamasını KESİNLİKLE önleyen parametre
        creationflags = 0
        if platform.system().lower() == 'windows':
            creationflags = subprocess.CREATE_NO_WINDOW
            
        # Google DNS'e paket yolla
        response = subprocess.call(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=creationflags)
        is_connected = (response == 0)
        
        if root:
            try:
                hud = tk.Toplevel(root)
                hud.overrideredirect(True)
                hud.attributes("-topmost", True, "-alpha", 0.9)
                hud.geometry("350x80+10+10")
                
                # İnternet yoksa kırmızı (tehlike), varsa turkuaz (güvenli) renk tonları
                bg_color = "#001a33" if is_connected else "#330000"
                fg_color = "#00ffcc" if is_connected else "#ff3333"
                hud.configure(bg=bg_color)
                
                tk.Label(hud, text="🌐 SİBER AĞ MONİTÖRÜ", font=("Courier", 12, "bold"), fg=fg_color, bg=bg_color).pack(pady=5)
                
                status_text = "Bağlantı Stabil (Ping: Google DNS)" if is_connected else "DİKKAT: Ana sunucuyla bağlantı koptu!"
                tk.Label(hud, text=status_text, font=("Courier", 9), fg="white", bg=bg_color).pack()
                
                if is_connected: winsound.Beep(600, 200)
                else: winsound.Beep(1000, 500) # Hata durumu için uzun tiz ses
                
                root.after(4000, hud.destroy)
            except: pass
            
        if is_connected:
            return "Ağ bağlantısı stabil patron. Sistemler tüm dünyaya açık."
        else:
            return "Patron, dış dünyayla bağlantımız koptu. Lütfen modemi veya Wi-Fi ağını acil kontrol edin."
            
    except Exception as e:
        return f"Ağ kontrol modülü başlatılamadı patron: {str(e)}"