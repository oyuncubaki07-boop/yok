import os
import time
import threading
import tkinter as tk
import winsound
import pyautogui

def _enforce_lockdown(minutes, player):
    apps_to_kill = ["discord.exe", "steam.exe", "epicgameslauncher.exe", "valorant.exe"]
    end_time = time.time() + (minutes * 60)
    while time.time() < end_time:
        for app in apps_to_kill:
            try:
                os.system(f"taskkill /f /im {app} >nul 2>&1")
            except: pass # Uygulama zaten kapalıysa sessizce geç
        time.sleep(10)
    if player: player.write_log("SYS: 🛑 Odaklanma kilidi kalktı. Zirveye bir adım daha yaklaştın.")

def lockdown_protocol(parameters=None, player=None, root=None):
    params = parameters or {}
    level = params.get("level", "focus").lower()
    
    try:
        # PANİK MODU: Her şeyi acil kapat
        if level in ["panic", "panik", "acil"]:
            if player: player.write_log("SYS: ☢️ PANİK PROTOKOLÜ: Kritik uygulamalar sonlandırılıyor.")
            os.system("taskkill /f /im chrome.exe >nul 2>&1")
            os.system("taskkill /f /im opera.exe >nul 2>&1")
            pyautogui.hotkey('win', 'd') 
            return "Panik protokolü devrede patron. Tüm tarayıcılar acil kapatıldı ve ekran temizlendi."

        # KİLİT MODU: Bilgisayarın başından kalktığında Windows'u kilitler
        elif level in ["away", "kilit", "kilitle"]:
            if player: player.write_log("SYS: 🔒 KALE MODU: Sistem kilitleniyor.")
            try: pyautogui.press("playpause") # Çalan müziği susturur
            except: pass
            time.sleep(0.5)
            os.system("rundll32.exe user32.dll,LockWorkStation")
            return "Sistem kilitlendi. Siz dönene kadar kale bende patron."
            
        # ODAK MODU: Oyunları ve Discord'u yasaklar
        else: 
            minutes = params.get("minutes", 60)
            threading.Thread(target=_enforce_lockdown, args=(minutes, player), daemon=True).start()
            
            if root:
                try:
                    hud = tk.Toplevel(root)
                    hud.overrideredirect(True)
                    hud.attributes("-topmost", True, "-alpha", 0.9)
                    hud.geometry("400x90+10+10")
                    hud.configure(bg="#330000")
                    tk.Label(hud, text="🛑 MUTLAK ODAK AKTİF", font=("Courier", 12, "bold"), fg="#ff3333", bg="#330000").pack(pady=5)
                    tk.Label(hud, text=f"{minutes} dakika boyunca oyun ve sohbet ağları kesildi.", font=("Courier", 9), fg="white", bg="#330000").pack()
                    winsound.Beep(400, 300)
                    root.after(5000, hud.destroy)
                except: pass
                
            return f"Odaklanma kilidi aktif edildi. {minutes} dakika boyunca dikkatinizi dağıtacak uygulamalar engellenecek."

    except Exception as e:
        return f"Kilit protokolünde bir sorun yaşandı patron: {str(e)}"