import webbrowser
from urllib.parse import quote_plus
import tkinter as tk
import winsound

def weather_report(parameters=None, player=None, root=None):
    params = parameters or {}
    city = params.get("city", "Konya") 
    
    try:
        if player: player.write_log(f"SYS: ☁️ Hava durumu radarı aktif: {city}")
        
        # Güvenli URL şifreleme (Boşluklar ve Türkçe karakterlerin sistemi çökertmesini KESİN engeller)
        search_query = quote_plus(f"{city} hava durumu")
        url = f"https://www.google.com/search?q={search_query}"
        
        # Tarayıcıda aç
        webbrowser.open(url)
        
        if root:
            try:
                hud = tk.Toplevel(root)
                hud.overrideredirect(True)
                hud.attributes("-topmost", True, "-alpha", 0.9)
                hud.geometry("300x70+10+10")
                hud.configure(bg="#00152b")
                tk.Label(hud, text=f"☁️ HAVA DURUMU: {city.upper()}", font=("Courier", 11, "bold"), fg="#66b3ff", bg="#00152b").pack(pady=5)
                tk.Label(hud, text="Uydu verileri yansıtılıyor...", font=("Courier", 9), fg="white", bg="#00152b").pack()
                winsound.Beep(500, 200)
                root.after(3000, hud.destroy)
            except: pass
            
        return f"{city.capitalize()} için uydu haritasını ve güncel hava durumunu ekranınıza yansıttım patron."
        
    except Exception as e:
        return f"Uydu verileri çekilirken bir hata oluştu patron: {str(e)}"