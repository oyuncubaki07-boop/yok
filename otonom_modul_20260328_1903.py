# AÇIKLAMA: Bu fonksiyon, verilen bir metni tanımlanmış anahtar kelimeler kullanarak belirli kategorilere ayırır.
# Özellikle metinleri otomatik etiketlemek, sınıflandırmak, ilgili birimlere yönlendirmek veya basit içerik filtrelemesi yapmak için kullanılabilir.
# Çıktı olarak, metnin eşleştiği kategorileri ve bir durum mesajını içeren bir sözlük döndürür.
def categorize_text_by_keywords(parameters=None, player=None, root=None):
    """
    Verilen bir metni, tanımlanmış anahtar kelimeler kullanarak kategorize eder.

    Args:
        parameters (dict, optional): Aşağıdaki anahtarları içeren bir sözlük:
            'text' (str): Kategorize edilecek metin.
            'categories' (dict): Anahtarları kategori isimleri (str) ve
                                   değerleri o kategoriye ait anahtar kelimelerin listesi (list of str) olan bir sözlük.
                                   Örnek: {'İş': ['toplantı', 'rapor'], 'Kişisel': ['yemek', 'aile']}
        player (any, optional): Oyuncu nesnesi, gerekliyse. Varsayılan olarak None.
        root (any, optional): Kök nesnesi, gerekliyse. Varsayılan olarak None.

    Returns:
        dict: İşlemin başarısını ('success'), eşleşen kategorilerin listesini ('categories')
              ve bir mesajı ('message' veya 'error') içeren bir sözlük.
              Başarılı yanıt örneği: {'success': True, 'categories': ['İş', 'Acil'], 'message': 'Metin şu kategorilerle eşleşiyor: İş, Acil'}
              Hata yanıtı örneği: {'success': False, 'error': "Hata: 'text' parametresi geçerli bir metin olmalıdır."}
    """
    if parameters is None:
        return {'success': False, 'error': "Hata: 'parameters' eksik. 'text' ve 'categories' anahtarlarını içermelidir."}

    text = parameters.get('text')
    categories_dict = parameters.get('categories')

    if not isinstance(text, str) or not text:
        return {'success': False, 'error': "Hata: 'text' parametresi geçerli bir metin olmalıdır."}
    if not isinstance(categories_dict, dict) or not categories_dict:
        return {'success': False, 'error': "Hata: 'categories' parametresi geçerli bir kategori sözlüğü olmalıdır."}

    matched_categories = []
    # Büyük/küçük harf duyarsız eşleşme için metni küçük harfe çevir.
    text_lower = text.lower()

    for category_name, keywords in categories_dict.items():
        if not isinstance(keywords, list):
            # Anahtar kelimeler listesi olmayan kategorileri atla.
            continue

        for keyword in keywords:
            if not isinstance(keyword, str) or not keyword:
                # Geçersiz anahtar kelimeleri (boş veya string olmayan) atla.
                continue

            # Anahtar kelimenin metin içinde geçip geçmediğini kontrol et.
            # Not: Bu, alt dize (substring) eşleşmesidir. Tam kelime eşleşmesi için
            # metni kelimelere ayırıp daha karmaşık bir kontrol gerekebilir.
            if keyword.lower() in text_lower:
                matched_categories.append(category_name)
                # Bir kategori için eşleşme bulunduğunda, bu kategorinin diğer anahtar kelimelerini kontrol etmeye gerek yok.
                break  # Bir sonraki kategoriye geç.

    if not matched_categories:
        return {'success': True, 'categories': [], 'message': "Metin hiçbir kategoriyle eşleşmedi."}
    else:
        return {'success': True, 'categories': matched_categories, 'message': f"Metin şu kategorilerle eşleşiyor: {', '.join(matched_categories)}"}