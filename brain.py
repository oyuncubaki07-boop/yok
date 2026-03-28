import time
import psutil
import datetime
import threading
import pyautogui
import ctypes
from pathlib import Path

# Çekirdek Sistemleri (Güncellenmiş Modüller)
from actions.lockdown_protocol import lockdown_protocol
from actions.performance_boost import performance_boost
from actions.workspace_mode import workspace_mode
from actions.night_mode import night_mode
from actions.morning_briefing import morning_briefing
from actions.security_mode import security_mode

class JarvisConsciousness:
    def _background_api_check(self):
        """Tüm API anahtarlarını arka planda kontrol eder, sorun varsa otomatik düzeltme/güncelleme ve kullanıcıya bildirim gönderir."""
        import traceback
        from actions.evrim_motoru import yeni_ozellik_yazdir
        while self.is_active:
            try:
                api_keys = self.player._get_api_keys() if hasattr(self.player, '_get_api_keys') else {}
                feedback = []
                # Her anahtar için basit bir kontrol ve test
                for key_name in ["gemini_api_key", "openrouter_api_key", "mistral_api_key", "cohere_api_key"]:
                    key = api_keys.get(key_name)
                    if not key or len(key.strip()) < 10:
                        feedback.append(f"API anahtarı eksik veya hatalı: {key_name}")
                # Gerekirse otomatik güncelleme/iyileştirme
                if feedback:
                    self.player.write_log("SYS: API anahtarlarında sorun tespit edildi, otomatik düzeltme başlatılıyor...")
                    try:
                        yeni_ozellik_yazdir(self.player)
                        self.player.write_log("SYS: Otomatik düzeltme/güncelleme tamamlandı.")
                    except Exception as fixerr:
                        self.player.write_log(f"SYS: Otomatik düzeltme başarısız: {fixerr}")
                        self.player.write_log(f"SYS: Kullanıcıya bildir: {', '.join(feedback)}")
                else:
                    self.player.write_log("SYS: Tüm API anahtarları ve bağlantılar sorunsuz.")
            except Exception as e:
                self.player.write_log(f"SYS: Arka plan API kontrolünde hata: {e}\n{traceback.format_exc()}")
            # 1 saatte bir kontrol et
            time.sleep(3600)

    def __init__(self, ui_player):
        self.player = ui_player
        self.is_active = True
        self.current_state = "IDLE" # IDLE, WORK, GAMING, SLEEP
        # 🚨 INSOMNIA PROTOKOLÜ: Jarvis çalıştığı sürece Windows asla uyku moduna geçemez.
        # ES_CONTINUOUS (0x80000000) | ES_SYSTEM_REQUIRED (0x00000001)
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
        # Otonom damarları başlat
        threading.Thread(target=self._time_awareness, daemon=True).start()
        threading.Thread(target=self._behavior_analyzer, daemon=True).start()
        threading.Thread(target=self._hardware_reflex, daemon=True).start()
        threading.Thread(target=self._auto_update, daemon=True).start()
        threading.Thread(target=self._background_api_check, daemon=True).start()
        self.player.write_log("SYS: Bilinç motoru ve Uykusuzluk (Insomnia) Protokolü çevrimiçi.")

    def _auto_update(self):
        """Her gün 00:00-06:00 arası otomatik güncelleme ve manuel tetikleme desteği."""
        from actions.evrim_motoru import gunluk_otonom_guncelleme
        while self.is_active:
            now = datetime.datetime.now()
            # 00:00-06:00 arası otomatik güncelleme
            if 0 <= now.hour < 6:
                try:
                    self.player.write_log("SYS: Otonom güncelleme başlatılıyor...")
                    gunluk_otonom_guncelleme(self.player)
                except Exception as e:
                    self.player.write_log(f"SYS: Otonom güncelleme hatası: {e}")
                # Günde bir kez tetiklenmesi için 6 saat bekle
                time.sleep(21600)
            else:
                # Saat aralığı dışında ise 10 dakika bekle
                time.sleep(600)

    def manuel_guncelleme(self):
        """Kullanıcı istediğinde manuel güncelleme tetikler."""
        from actions.evrim_motoru import yeni_ozellik_yazdir
        try:
            self.player.write_log("SYS: Manuel güncelleme başlatılıyor...")
            yeni_ozellik_yazdir(self.player)
        except Exception as e:
            self.player.write_log(f"SYS: Manuel güncelleme hatası: {e}")

    def _time_awareness(self):
        """Zamana dayalı otonom kararlar alır."""
        morning_greeted = False
        while self.is_active:
            now = datetime.datetime.now()

            # Sabah Protokolü (06:30)
            if now.hour == 6 and now.minute == 30 and not morning_greeted:
                self.player.write_log("SYS: Uyanma vakti. Otonom sabah brifingi başlatılıyor...")
                morning_briefing(player=self.player)
                morning_greeted = True

            # Gece Modu (23:00'ten sonra sistemi otomatik sessize al)
            elif now.hour >= 23 and self.current_state != "SLEEP":
                self.current_state = "SLEEP"
                night_mode(player=self.player)
                self.player.write_log("SYS: Gece sessizliği aktif. Çevreyi rahatsız etmeden çalışmaya devam.")

            time.sleep(60)

    def _behavior_analyzer(self):
        """Kullanıcının ne yaptığını analiz edip disiplin uygular."""
        while self.is_active:
            open_apps = [p.name().lower() for p in psutil.process_iter(['name'])]
            
            # Eğer saat gece 01:00 ile 05:00 arasıysa ve oyun açıldıysa:
            now = datetime.datetime.now()
            if 1 <= now.hour <= 5:
                if any(game in open_apps for game in ["steam.exe", "epicgameslauncher.exe", "valorant.exe"]):
                    self.player.write_log("SYS: İhlal tespit edildi. Hedeflerinden sapıyorsun.")
                    lockdown_protocol({"level": "focus", "minutes": 60}, player=self.player)
                    self.player.write_log("SYS: Oyunlar 1 saat kilitlendi. Zirveye giden yol disiplinden geçer. Çalışma istasyonunu açıyorum.")
                    workspace_mode(player=self.player)
            
            time.sleep(30)

    def _hardware_reflex(self):
        """Donanım sınırlandığında otomatik performans/temizlik yapar."""
        while self.is_active:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            
            if cpu > 90 or ram > 85:
                self.player.write_log(f"SYS: Sistem darboğazı tespit edildi (CPU: %{cpu}, RAM: %{ram}). Performans protokolü başlatılıyor.")
                performance_boost(player=self.player) 
                time.sleep(300) 
                
            time.sleep(10)