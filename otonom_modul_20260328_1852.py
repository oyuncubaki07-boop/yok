# AÇIKLAMA: Bu fonksiyon, verilen metin girişlerini (örneğin, notlar, günlük kayıtları) tanımlanmış kategori kurallarına göre sınıflandırır ve organize edilmiş bir sözlük olarak döndürür.
def categorize_text_entries(parameters=None, player=None, root=None):
    """
    Verilen metin girişlerini (örneğin, notlar, günlük kayıtları, e-postalar)
    tanımlanmış kategori kurallarına göre sınıflandırır ve organize edilmiş bir sözlük olarak döndürür.
    Bu, büyük miktarda metinsel veriyi hızlıca anlamlandırmak ve düzenlemek için kullanışlıdır.

    Args:
        parameters (dict, optional): Fonksiyonun çalışması için gerekli parametreleri içeren bir sözlük.
                                     Şu anahtarları içermelidir:
                                     - 'entries' (list): Kategorize edilecek metin girişlerinin listesi (str).
                                     - 'category_rules' (dict): Anahtarları kategori isimleri (str), değerleri ise o kategoriyle
                                                                eşleşmesi gereken anahtar kelimelerin listesi (list of str) olan bir sözlük.
                                                                Bir giriş, ilk eşleştiği kategoriye atanır.
                                     - 'default_category_name' (str, optional): Hiçbir kategoriye uymayan girişler için varsayılan kategori adı.
                                                                                Varsayılan: 'Diğer'.
                                     - 'case_sensitive' (bool, optional): Anahtar kelime eşleşmesinin büyük/küçük harf duyarlı olup olmayacağını
                                                                          belirtir. Varsayılan: False (büyük/küçük harf duyarsız).
        player (object, optional): Oyuncu nesnesi, gerekirse. Bu fonksiyonda kullanılmaz.
        root (object, optional): Kök nesnesi, gerekirse. Bu fonksiyonda kullanılmaz.

    Returns:
        dict: Anahtarları kategori isimleri olan, değerleri ise o kategoriye ait metin girişlerinin listesi olan bir sözlük.
              Örneğin: {'Toplantı': ['Giriş 1', 'Giriş 2'], 'Proje A': ['Giriş 3'], 'Diğer': ['Giriş 4']}.

    Örnek Kullanım:
        params = {
            'entries': [
                "Toplantı tarihi 15 Mart olarak belirlendi. Gündem maddeleri hazır.",
                "Proje A için yeni gereksinimler eklendi, UI tasarımı güncellendi.",
                "Yeni müşteri potansiyeli araştırması başlatıldı, ilk temaslar yapıldı.",
                "15 Mart'ta bir sonraki toplantı. Katılımcı listesi onaylandı.",
                "Sunucu bakımı tamamlandı. Performans raporu hazırlandı.",
                "E-posta taslağı oluşturuldu.",
                "Önemli bir güvenlik açığı tespit edildi."
            ],
            'category_rules': {
                "Toplantı": ["toplantı", "tarih", "gündem", "katılımcı"],
                "Proje A Geliştirme": ["proje A", "gereksinim", "UI tasarımı", "modül A"],
                "Müşteri İlişkileri": ["müşteri", "potansiyel", "satış", "temas"],
                "Sistem Bakımı": ["sunucu bakımı", "performans raporu", "güvenlik açığı"]
            },
            'default_category_name': 'Belirsiz / Diğer',
            'case_sensitive': False
        }
        categorized_data = categorize_text_entries(parameters=params)
        # categorized_data şöyle bir çıktı verecektir:
        # {
        #     'Toplantı': [
        #         'Toplantı tarihi 15 Mart olarak belirlendi. Gündem maddeleri hazır.',
        #         "15 Mart'ta bir sonraki toplantı. Katılımcı listesi onaylandı."
        #     ],
        #     'Proje A Geliştirme': [
        #         'Proje A için yeni gereksinimler eklendi, UI tasarımı güncellendi.'
        #     ],
        #     'Müşteri İlişkileri': [
        #         'Yeni müşteri potansiyeli araştırması başlatıldı, ilk temaslar yapıldı.'
        #     ],
        #     'Sistem Bakımı': [
        #         'Sunucu bakımı tamamlandı. Performans raporu hazırlandı.',
        #         'Önemli bir güvenlik açığı tespit edildi.'
        #     ],
        #     'Belirsiz / Diğer': [
        #         'E-posta taslağı oluşturuldu.'
        #     ]
        # }
    """
    if not parameters or 'entries' not in parameters or 'category_rules' not in parameters:
        print("Hata: categorize_text_entries fonksiyonu için 'entries' ve 'category_rules' parametreleri sağlanmalıdır.")
        return {}

    entries = parameters['entries']
    category_rules = parameters['category_rules']
    default_category_name = parameters.get('default_category_name', 'Diğer')
    case_sensitive = parameters.get('case_sensitive', False)

    # Sonuçları depolamak için sözlüğü başlat
    categorized_results = {category: [] for category in category_rules.keys()}
    # Varsayılan kategori için yer aç
    categorized_results[default_category_name] = []

    for entry in entries:
        matched = False
        # Büyük/küçük harf duyarsız kontrol için girdiyi küçük harfe çevir
        entry_to_check = entry if case_sensitive else entry.lower()

        for category_name, keywords in category_rules.items():
            for keyword in keywords:
                # Anahtar kelimeyi de büyük/küçük harf duyarsız kontrol için küçük harfe çevir
                keyword_to_check = keyword if case_sensitive else keyword.lower()
                
                # Eğer anahtar kelime girişte bulunuyorsa
                if keyword_to_check in entry_to_check:
                    categorized_results[category_name].append(entry)
                    matched = True
                    break  # Bu giriş bu kategoriye eklendi, diğer anahtar kelimelere bakmaya gerek yok
            if matched:
                break  # Bu giriş bir kategoriye atandı, diğer kategorilere bakmaya gerek yok

        # Eğer giriş hiçbir kategoriye uymadıysa, varsayılan kategoriye ekle
        if not matched:
            categorized_results[default_category_name].append(entry)
            
    return categorized_results