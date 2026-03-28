import tkinter as tk
import winsound
import json
from pathlib import Path

# AÇIKLAMA: J.A.R.V.I.S.'in sahip olduğu tüm yetenekleri ve komutları ekranda şık bir arayüzle gösterir.

def show_help(parameters=None, player=None, root=None):
    try:
        if player:
            player.write_log("SYS: Dev Rehber güncel listeyle açılıyor...")

        help_text = [
            "🛡️ GÜVENLİK     : 'Güvenliği aç' (Kamera takibi)",
            "👻 HAYALET      : 'Gizliliği aç' (Ekranı saklar, sesi kısar)",
            "🌍 GÜNDEM       : 'Ne var ne yok?' (Haberleri okur)",
            "🎯 ODAK MODU    : 'Odak modunu aç' (Oyun/Çalışma modu)",
            "🎭 EĞLENCE      : 'Beni eğlendir' (Şaka, bilgi, Yeşil Hacker Ekranı)",
            "💾 YEDEKLEME    : 'Kendini yedekle' (Kodları arşivler)",
            "📊 DONANIM      : 'Bilgisayar ne alemde?' (CPU/RAM HUD)",
            "📋 PANO         : 'Panoyu oku' (Metni inceler)",
            "📸 EKRAN        : 'Ekranda ne görüyorsun?'",
            "📝 NOT ALICI    : 'Şunları not al...'",
            "🧹 TEMİZLİK     : 'Sistemi temizle' (Temp siler)",
            "⏰ ALARM        : '06:30 alarmını kur' (Hafta içi uyanma)",
            "🔒 KALKAN       : 'Sistemi kilitle' (PC kilitler)",
            "🚀 İSTASYON     : 'Çalışma istasyonunu kur' (Uygulamalar)",
            "☢️ PANİK        : 'Her şeyi kapat' (Tarayıcıları öldürür)",
            "🍿 SİNEMA       : 'Sinema modunu aç/kapat'",
            "🎛️ HOLOGRAM     : 'Hologramı aç' (Büyük panel)",
            "💽 GARDİYAN     : 'İndirilenleri tara' (Güvenlik)",
            "📦 KARA KUTU    : 'Kara kutuyu aç' (Çökme raporu)",
            "👁️ GÖZLEMCİ     : 'Gözlemciyi başlat' (Hata takibi)",
            "🧬 BİYOMETRİK   : 'Biyometrik kalkanı aç' (Yüz kilit)",
            "🛡️ SIZINTI      : 'Hesaplarımı kontrol et' (Breach Watch)",
            "🚀 OTO-PİLOT    : 'Otomatik pilotu başlat'",
            "",
            "--- YENİ EKLENEN OTONOM SİSTEMLER ---",
            "📍 KONUM        : 'Ev konumumu WhatsApp'tan at' (share_location)",
            "🔄 EVRİM MOTORU : Arka planda 24 saatte bir yeni kod yazar (Otonom)",
            "❓ GERİ BİLDİRİM : Anlamsız bir şey söylendiğinde 'Anlayamadım' uyarısı verir."
        ]

        # config/updates.json dosyasından son güncellemeleri ekle
        try:
            base = Path(__file__).resolve().parent.parent
            updates_file = base / "config" / "updates.json"
            if updates_file.exists():
                data = json.loads(updates_file.read_text(encoding="utf-8"))
                if data:
                    # Bulunduğu yere güncellemeleri ekle: separator'dan sonra
                    sep = '--- YENİ EKLENEN OTONOM SİSTEMLER ---'
                    try:
                        idx = help_text.index(sep)
                    except ValueError:
                        idx = len(help_text)
                    entries = []
                    for e in data[:6]:
                        ts = e.get('ts','')[:19]
                        file = e.get('file','')
                        desc = e.get('desc','')
                        entries.append(f"🔔 {ts} — {file}: {desc}")
                    if entries:
                        help_text[idx+1:idx+1] = entries
        except Exception as ex:
            if player:
                try:
                    player.write_log(f"SYS: Güncelleme okunamadı: {ex}")
                except Exception:
                    pass

        if root:
            try:
                hud = tk.Toplevel(root)
                hud.overrideredirect(True)
                hud.attributes("-topmost", True, "-alpha", 0.95)
                hud.geometry("800x650+10+10")
                hud.configure(bg="#00152b")

                tk.Label(hud, text="🤖 J.A.R.V.I.S. KOMUT PROTOKOLLERİ", font=("Courier", 16, "bold"), fg="#00e6e6", bg="#00152b").pack(pady=15)

                content = "\n".join(help_text)
                txt = tk.Label(hud, text=content, font=("Courier", 10), fg="white", bg="#00152b", justify="left")
                txt.pack(padx=20, pady=5)

                tk.Button(hud, text="[ KAPAT ]", bg="#cc0000", fg="white", font=("Courier", 10, "bold"), command=hud.destroy).pack(pady=15)

                winsound.Beep(500, 100)
                winsound.Beep(700, 150)
            except Exception:
                pass

        return "Tüm sistem yeteneklerimi ve komut rehberini ekranınıza yansıttım patron."

    except Exception as e:
        return f"Rehber açılırken bir sorun yaşandı patron: {str(e)}"