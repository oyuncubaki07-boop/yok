import os
import shutil
import tkinter as tk
import winsound

def system_maintenance(parameters=None, player=None, root=None):
    try:
        if player: player.write_log("SYS: 🧹 Sistem temizliği başlatılıyor...")
        
        # Windows'un çöp klasörleri
        temp_folders = [
            os.environ.get('TEMP'),
            os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Temp'),
            os.path.join(os.environ.get('WINDIR', 'C:\\Windows'), 'Prefetch')
        ]
        
        silinen_dosya = 0
        
        for folder in temp_folders:
            if folder and os.path.exists(folder):
                for item in os.listdir(folder):
                    item_path = os.path.join(folder, item)
                    try:
                        # Eğer dosya kullanımdaysa hata verir, try ile çökmesini engelliyoruz!
                        if os.path.isfile(item_path) or os.path.islink(item_path):
                            os.unlink(item_path)
                            silinen_dosya += 1
                        elif os.path.isdir(item_path):
                            shutil.rmtree(item_path)
                            silinen_dosya += 1
                    except:
                        pass # İnatçı/kullanımdaki dosyayı atla, yola devam et.

        if root:
            try:
                hud = tk.Toplevel(root)
                hud.overrideredirect(True)
                hud.attributes("-topmost", True, "-alpha", 0.9)
                hud.geometry("350x80+10+10")
                hud.configure(bg="#001a00")
                tk.Label(hud, text="🧹 SİSTEM TEMİZLENDİ", font=("Courier", 12, "bold"), fg="#00ff00", bg="#001a00").pack(pady=5)
                tk.Label(hud, text=f"{silinen_dosya} gereksiz dosya kalıcı silindi.", font=("Courier", 9), fg="white", bg="#001a00").pack()
                winsound.Beep(600, 150)
                winsound.Beep(800, 200)
                root.after(4000, hud.destroy)
            except: pass

        return f"Sistem temizliği tamamlandı patron. {silinen_dosya} adet gereksiz çöp dosya imha edildi ve alan açıldı."
        
    except Exception as e:
        return f"Temizlik sırasında beklenmedik bir sistem engeline takıldım patron: {str(e)}"