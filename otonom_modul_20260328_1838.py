# AÇIKLAMA: Kullanıcının belirlediği bir konu veya genel bir durum için olası eylem adımları veya öneriler listesi oluşturur.
#           Bu fonksiyon, kullanıcının bir işe başlarken, bir sorunu çözerken veya belirli bir konuda ilerleme kaydederken
#           bir yol haritası çıkarmasına ve düşünmeye başlamasına yardımcı olmayı amaçlar.
def generate_action_plan_suggestions(parameters=None, player=None, root=None):
    if parameters is None:
        return "Lütfen bir konu veya durum belirtin. Örneğin: {'topic': 'yemek yapmak'} veya {'situation': 'bir proje başlatmak'}"

    topic = None
    situation = None

    # Parametreleri işleme: dict veya string olabilir.
    if isinstance(parameters, dict):
        topic = parameters.get('topic')
        situation = parameters.get('situation')
    elif isinstance(parameters, str):
        # Eğer parametre doğrudan bir string ise, bunu bir 'situation' olarak kabul edelim.
        situation = parameters
    
    response_parts = []
    
    if topic:
        response_parts.append(f"'{topic}' konusunda size yardımcı olmak için bazı önerilerim var:")
        if "yemek yapmak" in topic.lower():
            response_parts.append("- Hangi malzemeleriniz var kontrol edin.")
            response_parts.append("- Ne tür bir yemek istediğinize karar verin (hızlı, hafif, özel vb.).")
            response_parts.append("- İnternet veya tarif kitaplarından uygun bir tarif bulun.")
            response_parts.append("- Gerekli malzemeleri hazırlayın ve adımları takip edin.")
            response_parts.append("- Yemeği yaparken mutfağı düzenli tutmaya çalışın.")
        elif "yeni beceri öğrenmek" in topic.lower():
            response_parts.append("- Öğrenmek istediğiniz beceriyi net bir şekilde tanımlayın.")
            response_parts.append("- Kaynakları araştırın (kitaplar, kurslar, online dersler, mentorlar).")
            response_parts.append("- Küçük, yönetilebilir hedefler belirleyin.")
            response_parts.append("- Düzenli pratik yapmak için bir program oluşturun.")
            response_parts.append("- Geri bildirim alın ve hatalarınızdan ders çıkarın.")
        elif "problem çözmek" in topic.lower():
            response_parts.append("- Problemi net bir şekilde tanımlayın.")
            response_parts.append("- Olası nedenleri ve ilgili faktörleri analiz edin.")
            response_parts.append("- Farklı çözüm yolları için beyin fırtınası yapın.")
            response_parts.append("- Her bir çözümün potansiyel sonuçlarını değerlendirin.")
            response_parts.append("- En iyi çözümü seçin ve bir eylem planı oluşturun.")
            response_parts.append("- Çözümü uygulayın ve sonuçları izleyin.")
        elif "seyahat planlamak" in topic.lower():
            response_parts.append("- Nereye gitmek istediğinize karar verin.")
            response_parts.append("- Bütçenizi belirleyin.")
            response_parts.append("- Konaklama ve ulaşım seçeneklerini araştırın.")
            response_parts.append("- Yapılacaklar ve görülecek yerler için bir liste oluşturun.")
            response_parts.append("- Gerekli rezervasyonları ve belgeleri (pasaport, vize vb.) kontrol edin.")
        else:
            # Belirtilen konuya özel bir eşleşme bulunamazsa genel öneriler
            response_parts.append("- Hedefinizi veya amacınızı net bir şekilde belirleyin.")
            response_parts.append("- Mevcut durumunuzu veya başlangıç noktanızı analiz edin.")
            response_parts.append("- Olası adımları veya yolları araştırın.")
            response_parts.append("- Bir eylem planı oluşturun ve en önemli adımları önceliklendirin.")
            response_parts.append("- Başlayın ve ilerlemenizi düzenli olarak kontrol edin.")
            response_parts.append("- Gerekirse planınızı ayarlamaktan çekinmeyin.")

    elif situation:
        response_parts.append(f"'{situation}' durumu için bazı başlangıç önerilerim şunlardır:")
        if "proje başlatmak" in situation.lower():
            response_parts.append("- Projenin kapsamını ve hedeflerini tanımlayın.")
            response_parts.append("- Gerekli kaynakları (insan, zaman, malzeme) belirleyin.")
            response_parts.append("- Büyük projeyi küçük, yönetilebilir görevlere bölün.")
            response_parts.append("- Bir zaman çizelgesi ve önemli kilometre taşları oluşturun.")
            response_parts.append("- İlk adımı atın ve ilerlemeyi düzenli olarak takip edin.")
        elif "karar vermek" in situation.lower():
            response_parts.append("- Karar vermeniz gereken durumu netleştirin.")
            response_parts.append("- Tüm seçenekleri listeleyin.")
            response_parts.append("- Her seçeneğin artıları ve eksilerini değerlendirin.")
            response_parts.append("- Uzun ve kısa vadeli etkilerini düşünün.")
            response_parts.append("- İçgüdülerinize güvenin ama mantıkla da destekleyin.")
            response_parts.append("- Gerekirse güvendiğiniz kişilerden tavsiye alın.")
        elif "stresli hissediyorum" in situation.lower() or "morali bozuk" in situation.lower() or "motivasyon eksikliği" in situation.lower():
            response_parts.append("- Neden stresli/moralsiz/motivasyonsuz hissettiğinizi anlamaya çalışın.")
            response_parts.append("- Derin nefes egzersizleri veya kısa bir meditasyon yapmayı deneyin.")
            response_parts.append("- Kendinize küçük bir mola verin (yürüyüş, müzik dinleme, sevdiğiniz bir hobiye yönelme).")
            response_parts.append("- Başarabildiğiniz küçük bir görevi tamamlayın.")
            response_parts.append("- Bir arkadaşınızla veya aile üyenizle konuşun.")
            response_parts.append("- Gerekirse profesyonel destek almayı düşünün.")
        else:
            # Belirtilen duruma özel bir eşleşme bulunamazsa genel öneriler
            response_parts.append("- Mevcut durumu net bir şekilde anlamaya çalışın.")
            response_parts.append("- Olası hedeflerinizi veya çıkış yollarınızı belirleyin.")
            response_parts.append("- Başlamak için en basit ve en etkili adımı belirleyin.")
            response_parts.append("- Durumu küçük parçalara ayırarak adım adım ilerleyin.")
            response_parts.append("- İlerledikçe durumu yeniden değerlendirin ve planınızı güncelleyin.")
    else:
        return "Belirtilen konu veya durum için özel bir öneri bulamadım. Ancak genel olarak: Bir hedefe ulaşmak için küçük adımlar atın, düzenli ilerleme kaydedin ve esnek olun. Her zaman ilk adımı atmak en zorudur, ama aynı zamanda en önemlisidir."

    return "\n".join(response_parts)