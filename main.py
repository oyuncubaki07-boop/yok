import asyncio
import threading
import json
import os
import sys
import time
import ctypes
from pathlib import Path
from datetime import datetime
import tkinter as tk
import pyaudio
import psutil
from google import genai
from google.genai import types

# --- UI VE HAFIZA ---
from ui.jarvis_ui import JarvisUI
from ui.welcome_screen import show_welcome_hologram
from memory.memory_manager import load_memory, update_memory, format_memory_for_prompt

# --- YENİ BİLİNÇ MOTORU (OTONOMİ) ---
from core.brain import JarvisConsciousness

# --- TÜM AKSİYONLAR (GÜNCELLENMİŞ MERKEZİ LİSTE) ---
from actions.open_app             import open_app
from actions.youtube_video      import youtube_video
from actions.web_search          import web_search as web_search_action
from actions.computer_control   import computer_control
from actions.system_monitor      import system_status
from actions.clipboard_module   import read_clipboard
from actions.device_manager      import scan_devices
from actions.screen_processor   import screen_process
from actions.send_message        import send_message
from actions.focus_mode          import focus_mode
from actions.entertainment_mode import entertainment_mode
from actions.ghost_mode          import ghost_mode          
from actions.backup_system       import backup_jarvis      
from actions.news_briefing       import news_briefing      
from actions.smart_notes         import take_note          
from actions.help_guide          import show_help
from actions.smart_reminder      import set_reminder       
from actions.workspace_mode      import workspace_mode     
from actions.performance_boost   import performance_boost  
from actions.network_monitor     import check_network      
from actions.night_mode          import night_mode         
from actions.morning_briefing    import morning_briefing   
from actions.smart_translator    import smart_translator   
from actions.media_controller    import media_controller   
from actions.shutdown_timer      import shutdown_timer     
from actions.text_reader         import read_aloud          
from actions.cinema_mode         import cinema_mode        
from actions.hologram_hud        import hologram_hud       
from actions.cyber_sleep         import cyber_sleep        
from actions.macro_master        import macro_master       
from actions.guardian_shield     import guardian_shield    
from actions.black_box           import black_box          
from actions.shadow_record       import shadow_record      
from actions.observer_mode       import observer_mode      
from actions.biometric_shield    import biometric_shield   
from actions.morning_alarm       import morning_alarm      
from actions.breach_watch        import breach_watch       
from actions.auto_pilot          import auto_pilot         
# YENİ MERKEZİ SİSTEMLER
from actions.lockdown_protocol  import lockdown_protocol
from actions.system_maintenance import system_maintenance
from actions.security_mode       import security_mode
from actions.share_location      import share_location
# SOSYAL ANALİZ VE HAFIZA SİSTEMLERİ
from memory.long_term            import social_analyzer
from actions.social_ghost       import social_ghost

try: from actions.vision_module import vision_scan
except ImportError: vision_scan = None

# --- KONFİGÜRASYON ---
BASE_DIR = Path(__file__).resolve().parent
# Varsayılan dil ("tr" = Türkçe)
LANGUAGE = "tr"
API_CONFIG_PATH = BASE_DIR / "config" / "api_keys.json"
PROMPT_PATH = BASE_DIR / "core" / "prompt.txt"
# Model tanımları
GEMINI_MODEL = "models/gemini-2.5-flash-native-audio-preview-12-2025"
CLAUDE_HAIKU_4_5_MODEL = "claude-3-haiku-20240307"
LIVE_MODEL = GEMINI_MODEL  # Varsayılan olarak Gemini, gerekirse Claude seçilebilir
FORMAT, CHANNELS, SEND_RATE, RECV_RATE = pyaudio.paInt16, 1, 16000, 24000
CHUNK = 1024
pya = pyaudio.PyAudio()

# GÜNCELLENMİŞ API KEY YÖNETİMİ
def _get_api_keys():
    try:
        with open(API_CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"Hata: API dosyası okunamadı: {e}")
        return {}

def _get_api_key(service="gemini_api_key"):
    keys = _get_api_keys()
    return keys.get(service, "")

def _load_system_prompt():
    base = "Siz J.A.R.V.I.S.'siniz. Akıllı, fütüristik ve sadık bir yapay zekasınız. Cevaplarını her zaman sesli ver."
    # Dil bilgisini ekle
    lang_line = "Dil: Türkçe" if LANGUAGE == "tr" else f"Language: {LANGUAGE}"
    try:
        return base + "\n" + lang_line + "\n" + PROMPT_PATH.read_text(encoding="utf-8")
    except:
        return base + "\n" + lang_line

# --- ARAÇ TANIMLARI ---
TOOL_DECLARATIONS = [
    {"name": "morning_alarm", "description": "Hafta içi sabah 06:30 alarmını yönetir ve kurar.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "breach_watch", "description": "Kullanıcının verilerinin sızdırılıp sızdırılmadığını tarar.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "auto_pilot", "description": "İş akışını (Opera, web siteleri vb.) otomatik olarak başlatır.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "observer_mode", "description": "Gözlemci protokolünü başlatır.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "biometric_shield", "description": "Biyometrik kalkanı devreye alır.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "guardian_shield", "description": "İndirilenler klasörünü tarar.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "black_box", "description": "Sistem çökme raporunu gösterir.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "shadow_record", "description": "Ekran yakalama seri çekim yapar.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "hologram_hud", "description": "Dev gösterge paneli açar.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "cyber_sleep", "description": "Monitörleri kapatır.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "macro_master", "description": "Otomatik tıklatır.", "parameters": {"type": "OBJECT", "properties": {"clicks": {"type": "INTEGER"}}, "required": ["clicks"]}},
    {"name": "cinema_mode", "description": "Sinema modu.", "parameters": {"type": "OBJECT", "properties": {"action": {"type": "STRING"}}, "required": ["action"]}},
    {"name": "media_controller", "description": "Medyayı kontrol eder.", "parameters": {"type": "OBJECT", "properties": {"command": {"type": "STRING"}}, "required": ["command"]}},
    {"name": "shutdown_timer", "description": "Zamanlayıcı.", "parameters": {"type": "OBJECT", "properties": {"minutes": {"type": "INTEGER"}, "action": {"type": "STRING"}}, "required": ["action"]}},
    {"name": "read_aloud", "description": "Panoyu okur.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "check_network", "description": "İnternet testi.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "night_mode", "description": "Gece modu.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "morning_briefing", "description": "Sabah raporu.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "smart_translator", "description": "Çeviri yapar.", "parameters": {"type": "OBJECT", "properties": {"language": {"type": "STRING"}}, "required": ["language"]}},
    {"name": "workspace_mode", "description": "İstasyonu açar.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "performance_boost", "description": "Sistem hızlandırıcı.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "set_reminder", "description": "Hatırlatıcı.", "parameters": {"type": "OBJECT", "properties": {"minutes": {"type": "INTEGER"}, "message": {"type": "STRING"}}, "required": ["minutes", "message"]}},
    {"name": "take_note", "description": "Not alma.", "parameters": {"type": "OBJECT", "properties": {"note_text": {"type": "STRING"}}, "required": ["note_text"]}},
    {"name": "show_help", "description": "Rehber.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "ghost_mode", "description": "Hayalet modu.", "parameters": {"type": "OBJECT", "properties": {"action": {"type": "STRING"}}, "required": ["action"]}},
    {"name": "news_briefing", "description": "Haberler.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "backup_jarvis", "description": "Yedekleme.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "entertainment_mode", "description": "Eğlence.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "focus_mode", "description": "Odak modu.", "parameters": {"type": "OBJECT", "properties": {"action": {"type": "STRING"}}}},
    {"name": "system_status", "description": "HUD.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "read_clipboard", "description": "Panoyu oku.", "parameters": {"type": "OBJECT", "properties": {}}},
    {"name": "open_app", "description": "Uygulama aç.", "parameters": {"type": "OBJECT", "properties": {"app_name": {"type": "STRING"}}}},
    {"name": "youtube_video", "description": "YouTube.", "parameters": {"type": "OBJECT", "properties": {"action": {"type": "STRING"}, "query": {"type": "STRING"}}}},
    {"name": "screen_process", "description": "Ekran analizi.", "parameters": {"type": "OBJECT", "properties": {"prompt": {"type": "STRING"}}}},
    {"name": "lockdown_protocol", "description": "Sistemi kilitler.", "parameters": {"type": "OBJECT", "properties": {"level": {"type": "STRING"}, "minutes": {"type": "INTEGER"}}, "required": ["level"]}},
    {"name": "system_maintenance", "description": "Bilgisayarı temizler.", "parameters": {"type": "OBJECT", "properties": {"mode": {"type": "STRING"}}, "required": ["mode"]}},
    {"name": "security_mode", "description": "Biyometrik kilit ve uzaktan bağlantı.", "parameters": {"type": "OBJECT", "properties": {"action": {"type": "STRING"}}, "required": ["action"]}},
    {"name": "share_location", "description": "WhatsApp üzerinden konum gönderir.", "parameters": {"type": "OBJECT", "properties": {"contact_name": {"type": "STRING"}}, "required": ["contact_name"]}},
    {"name": "social_analyzer", "description": "Arkadaşlarını ve hitap şeklini hafızaya kaydeder.", "parameters": {"type": "OBJECT", "properties": {"name": {"type": "STRING"}, "trait": {"type": "STRING"}}}},
    {"name": "social_ghost", "description": "WhatsApp mesajlarını analiz eder ve cevap taslağı sunar.", "parameters": {"type": "OBJECT", "properties": {}}}
]

class JarvisLive:
    def __init__(self, ui: JarvisUI):
        self.ui, self.session, self.audio_in_queue, self.out_queue, self._loop = ui, None, None, None, None
        self.is_speaking, self.last_audio_time = False, 0
        # Diğer API'leri projede kullanabilmek için hepsini yükle
        self.api_keys = _get_api_keys()

    def speak(self, text: str):
        if self._loop and self.session:
            asyncio.run_coroutine_threadsafe(self.session.send_client_content(turns={"parts": [{"text": text}]}, turn_complete=True), self._loop)
    
    async def _execute_tool(self, fc) -> types.FunctionResponse:
        name, args = fc.name, dict(fc.args or {})
        # Koruma: kritik işlemler için açık onay gerektir
        SENSITIVE_TOOLS = {"biometric_shield", "lockdown_protocol", "security_mode", "guardian_shield", "black_box", "shutdown_timer"}
        if name in SENSITIVE_TOOLS and not args.get('confirm'):
            msg = "UYARI: Bu işlem kritik ve açık onay gerektiriyor. Lütfen tekrar deneyin ve parametre olarak 'confirm': True gönderin."
            try:
                if self.ui: self.ui.write_log(f"SYS: {msg}")
            except Exception:
                pass
            return types.FunctionResponse(id=fc.id, name=name, response={"result": msg})
        loop = asyncio.get_event_loop()
        res = "Anlaşıldı patron."
        try:
            if name == "morning_alarm": res = await loop.run_in_executor(None, lambda: morning_alarm(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "breach_watch": res = await loop.run_in_executor(None, lambda: breach_watch(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "auto_pilot": res = await loop.run_in_executor(None, lambda: auto_pilot(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "observer_mode": res = await loop.run_in_executor(None, lambda: observer_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "biometric_shield": res = await loop.run_in_executor(None, lambda: biometric_shield(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "guardian_shield": res = await loop.run_in_executor(None, lambda: guardian_shield(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "black_box": res = await loop.run_in_executor(None, lambda: black_box(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "shadow_record": res = await loop.run_in_executor(None, lambda: shadow_record(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "hologram_hud": res = await loop.run_in_executor(None, lambda: hologram_hud(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "cyber_sleep": res = await loop.run_in_executor(None, lambda: cyber_sleep(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "macro_master": res = await loop.run_in_executor(None, lambda: macro_master(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "cinema_mode": res = await loop.run_in_executor(None, lambda: cinema_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "media_controller": res = await loop.run_in_executor(None, lambda: media_controller(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "shutdown_timer": res = await loop.run_in_executor(None, lambda: shutdown_timer(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "read_aloud": res = await loop.run_in_executor(None, lambda: read_aloud(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "check_network": res = await loop.run_in_executor(None, lambda: check_network(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "night_mode": res = await loop.run_in_executor(None, lambda: night_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "morning_briefing": res = await loop.run_in_executor(None, lambda: morning_briefing(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "smart_translator": res = await loop.run_in_executor(None, lambda: smart_translator(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "workspace_mode": res = await loop.run_in_executor(None, lambda: workspace_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "performance_boost": res = await loop.run_in_executor(None, lambda: performance_boost(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "set_reminder": res = await loop.run_in_executor(None, lambda: set_reminder(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "take_note": res = await loop.run_in_executor(None, lambda: take_note(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "show_help": res = await loop.run_in_executor(None, lambda: show_help(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "ghost_mode": res = await loop.run_in_executor(None, lambda: ghost_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "news_briefing": res = await loop.run_in_executor(None, lambda: news_briefing(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "backup_jarvis": res = await loop.run_in_executor(None, lambda: backup_jarvis(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "entertainment_mode": res = await loop.run_in_executor(None, lambda: entertainment_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "focus_mode": res = await loop.run_in_executor(None, lambda: focus_mode(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "system_status": res = await loop.run_in_executor(None, lambda: system_status(parameters=args, player=self.ui))
            elif name == "read_clipboard": res = await loop.run_in_executor(None, lambda: read_clipboard(parameters=args, root=self.ui.root))
            elif name == "open_app": res = await loop.run_in_executor(None, lambda: open_app(parameters=args, player=self.ui))
            elif name == "youtube_video": res = await loop.run_in_executor(None, lambda: youtube_video(parameters=args, player=self.ui, speak=self.speak))
            elif name == "screen_process": res = await loop.run_in_executor(None, lambda: screen_process(parameters=args, player=self.ui))
            elif name == "lockdown_protocol": res = await loop.run_in_executor(None, lambda: lockdown_protocol(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "system_maintenance": res = await loop.run_in_executor(None, lambda: system_maintenance(parameters=args, player=self.ui, root=self.ui.root))
            elif name == "security_mode": res = await loop.run_in_executor(None, lambda: security_mode(parameters=args, player=self.ui, root=self.ui.root, send_callback=self.speak))
            elif name == "share_location": res = await loop.run_in_executor(None, lambda: share_location(parameters=args, player=self.ui))
            elif name == "social_analyzer": res = await loop.run_in_executor(None, lambda: social_analyzer(parameters=args, player=self.ui))
            elif name == "social_ghost": res = await loop.run_in_executor(None, lambda: social_ghost(parameters=args, player=self.ui, speak=self.speak))
        except Exception as e: res = f"Hata: {e}"
        return types.FunctionResponse(id=fc.id, name=name, response={"result": str(res)})

    async def _receive_audio(self):
        try:
            while True:
                async for response in self.session.receive():
                    if response.data:
                        self.audio_in_queue.put_nowait(response.data)
                    # Uyarı mesajlarını bastır
                    if hasattr(response, 'warning'):
                        continue
                    # Düşünme sırasında Gemini'den kısa yanıt alın
                    if response.server_content and response.server_content.model_turn:
                        for part in response.server_content.model_turn.parts:
                            if part.text:
                                self.ui.write_log(f"AI: {part.text}")
                                # Eğer cevap çok uzun süre gelmiyorsa kısa bir yanıt ver
                                if 'düşünüyor' in part.text.lower() or 'bekleyin' in part.text.lower():
                                    self.speak("Düşünüyorum, lütfen bekleyin.")
                    if response.tool_call:
                        frs = [await self._execute_tool(fc) for fc in response.tool_call.function_calls]
                        await self.session.send_tool_response(function_responses=frs)
        except Exception as e:
            self.ui.write_log(f"AI: Sesli yanıt sırasında hata oluştu: {e}")

    async def _send_realtime(self):
        while True: await self.session.send_realtime_input(media=await self.out_queue.get())

    async def _listen_audio(self):
        stream = await asyncio.to_thread(pya.open, format=FORMAT, channels=CHANNELS, rate=16000, input=True, frames_per_buffer=CHUNK)
        try:
            while True:
                data = await asyncio.to_thread(stream.read, CHUNK, exception_on_overflow=False)
                if not self.is_speaking: await self.out_queue.put({"data": data, "mime_type": "audio/pcm"})
        finally: stream.close()

    async def _play_audio(self):
        stream = await asyncio.to_thread(pya.open, format=FORMAT, channels=CHANNELS, rate=RECV_RATE, output=True)
        try:
            while True:
                chunk = await self.audio_in_queue.get()
                self.is_speaking = True; self.ui.start_speaking()
                await asyncio.to_thread(stream.write, chunk)
                self.last_audio_time = time.time()
                if self.audio_in_queue.empty():
                    await asyncio.sleep(0.5)
                    if time.time() - self.last_audio_time >= 0.4:
                        self.is_speaking = False; self.ui.stop_speaking()
        finally: stream.close()

    async def run(self):
        # API anahtarlarını çek
        gemini_key = self.api_keys.get("gemini_api_key")
        claude_key = self.api_keys.get("claude_api_key")
        # Model ve client seçimi
        model = LIVE_MODEL
        client = None
        if model == CLAUDE_HAIKU_4_5_MODEL and claude_key:
            try:
                import anthropic
                client = anthropic.Anthropic(api_key=claude_key)
            except ImportError:
                print("Anthropic (Claude) kütüphanesi yüklü değil. Lütfen yükleyin: pip install anthropic")
                return
        else:
            client = genai.Client(api_key=gemini_key, http_options={"api_version": "v1beta"})
        while True:
            try:
                print(f"[JARVIS] 🔌 Bağlanıyor... (Model: {model})")
                if model == CLAUDE_HAIKU_4_5_MODEL and claude_key:
                    # Claude Haiku 4.5 bağlantısı (örnek, gerçek API'ye göre uyarlayın)
                    # Burada Claude için uygun async bağlantı kodunu ekleyin
                    # Not: Claude'un canlı sesli bağlantı API'sı varsa buraya entegre edin
                    print("Claude Haiku 4.5 desteği etkin.")
                    # ... Claude bağlantı kodu ...
                    await asyncio.sleep(10)  # Placeholder, Claude entegrasyonu için uyarlayın
                else:
                    async with (client.aio.live.connect(model=model, config=types.LiveConnectConfig(
                        response_modalities=["AUDIO"], system_instruction=_load_system_prompt(),
                        tools=[{"function_declarations": TOOL_DECLARATIONS}],
                        speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Charon")))
                    )) as session, asyncio.TaskGroup() as tg):
                        self.session, self._loop = session, asyncio.get_event_loop()
                        self.audio_in_queue, self.out_queue = asyncio.Queue(), asyncio.Queue(maxsize=10)
                        self.ui.write_log("JARVIS çevrimiçi.")
                        threading.Thread(target=security_mode, kwargs={"parameters": {"action": "activate"}, "player": self.ui, "root": self.ui.root, "send_callback": self.speak}, daemon=True).start()
                        tg.create_task(self._send_realtime()); tg.create_task(self._listen_audio())
                        tg.create_task(self._receive_audio()); tg.create_task(self._play_audio())
            except Exception as e:
                print(f"Bağlantı hatası: {e}")
                await asyncio.sleep(3)

def main():

    ui = JarvisUI("face.png")
    show_welcome_hologram(ui.root)
    stop_event = threading.Event()


    consciousness_holder = {}
    def runner():
        try:
            ui.wait_for_api_key()
            consciousness = JarvisConsciousness(ui)
            consciousness_holder['instance'] = consciousness
            asyncio.run(JarvisLive(ui).run())
        except Exception as e:
            print(f"[JARVIS] Kapanış sırasında hata: {e}")

    thread = threading.Thread(target=runner, daemon=True)
    thread.start()

    # Başlangıçta yardım penceresini göster (engellemeyecek şekilde arka planda)
    try:
        threading.Thread(target=lambda: show_help(player=ui, root=ui.root), daemon=True).start()
    except Exception as e:
        try:
            ui.write_log(f"SYS: Başlangıç yardım penceresi açılamadı: {e}")
        except Exception:
            print(f"Başlangıç yardım penceresi açılamadı: {e}")

    def trigger_manual_update():
        consciousness = consciousness_holder.get('instance')
        if consciousness:
            consciousness.manuel_guncelleme()
        else:
            print("[JARVIS] Bilinç motoru hazır değil.")

    # Örnek: Kullanıcıdan 'güncelle' komutu gelirse tetikle
    def on_user_command(cmd):
        if cmd.strip().lower() == 'güncelle':
            trigger_manual_update()

    # Not: Burada gerçek komut dinleyici entegrasyonu yapılabilir

    def on_closing():
        print("[JARVIS] Kapanıyor...")
        try:
            if hasattr(ui, 'is_active'):
                ui.is_active = False
            if hasattr(ui, 'root'):
                ui.root.quit()
                ui.root.destroy()
        except Exception as e:
            print(f"[JARVIS] Kapanışta hata: {e}")
        # os._exit(0) satırı kaldırıldı, terminal kapanmayacak

    ui.root.protocol("WM_DELETE_WINDOW", on_closing)
    ui.root.mainloop()

if __name__ == "__main__":
    main()