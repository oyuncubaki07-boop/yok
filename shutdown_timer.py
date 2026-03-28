import os
import tkinter as tk
import winsound
from tkinter import simpledialog

def shutdown_timer(parameters=None, player=None, root=None):
    params = parameters or {}
    minutes = params.get("minutes", 60)
    action = params.get("action", "set") # set, cancel
    PASSWORD = "2007"
    
    if action == "cancel":
        os.system("shutdown /a")
        if player: player.write_log("SYS: 🛑 Kapanma zamanlayıcısı iptal edildi.")
        return "Kapanma emri iptal edildi patron. Sistem çalışmaya devam edecek."
        
    # Kapanma süresini saniyeye çevirip Windows'a komut veriyoruz
    # Güvenlik: şifre kontrolü
    supplied = str(params.get("password", ""))
    if supplied != PASSWORD:
        # Eğer root varsa GUI ile şifre sor
        if root:
            try:
                pwd = simpledialog.askstring("Şifre Gerekiyor", "Lütfen kapanma şifresini girin:", show='*', parent=root)
                if pwd != PASSWORD:
                    if player: player.write_log("SYS: Kapanma onayı reddedildi veya yanlış şifre girildi.")
                    return "Yanlış şifre. Kapanma işlemi iptal edildi."
            except Exception:
                return "Şifre alınamadı; kapanma işlemi iptal edildi."
        else:
            return "Kapanma işlemi için şifre gerekli. 'password': '2007' parametresi ile tekrar deneyin."

    os.system(f"shutdown /s /t {minutes * 60}")
    if player: player.write_log(f"SYS: ⏱️ Sistem {minutes} dakika sonra kapanacak.")
    
    if root:
        hud = tk.Toplevel(root)
        hud.overrideredirect(True)
        hud.attributes("-topmost", True, "-alpha", 0.9)
        hud.geometry("350x80+10+10")
        hud.configure(bg="#4d0000")
        tk.Label(hud, text="⏱️ ZAMANLAYICI AKTİF", font=("Courier", 11, "bold"), fg="#ff4d4d", bg="#4d0000").pack(pady=5)
        tk.Label(hud, text=f"Sistem {minutes} dakika içinde kapanacak.", font=("Courier", 9), fg="white", bg="#4d0000").pack()
        winsound.Beep(1000, 300)
        root.after(5000, hud.destroy)
        
    return f"Zamanlayıcı devrede. Sistem tam {minutes} dakika sonra kendini tamamen kapatacak."