import time
import threading
import tkinter as tk
import winsound
import datetime

def _alarm_thread(alarm_time, player, root):
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        if now == alarm_time:
            if player: player.write_log(f"SYS: ⏰ ALARM ÇALIYOR: {alarm_time}")
            if root:
                try:
                    hud = tk.Toplevel(root)
                    hud.overrideredirect(True)
                    hud.attributes("-topmost", True, "-alpha", 0.95)
                    hud.geometry("450x150+10+10")
                    hud.configure(bg="#4d0000")
                    tk.Label(hud, text="⏰ UYANMA VAKTİ", font=("Courier", 20, "bold"), fg="#ff3333", bg="#4d0000").pack(pady=20)
                    tk.Label(hud, text=f"Saat: {alarm_time} - Günaydın Patron!", font=("Courier", 12), fg="white", bg="#4d0000").pack()
                    for _ in range(5):
                        winsound.Beep(800, 400)
                        time.sleep(0.1)
                    root.after(10000, hud.destroy)
                except: pass
            break 
        time.sleep(30) 

def morning_alarm(parameters=None, player=None, root=None):
    params = parameters or {}
    alarm_time = params.get("time", "06:30") 
    try:
        threading.Thread(target=_alarm_thread, args=(alarm_time, player, root), daemon=True).start()
        return f"Alarmınız {alarm_time} saatine kuruldu patron. Arka planda takipteyim."
    except Exception as e:
        return f"Alarm hatası: {str(e)}"