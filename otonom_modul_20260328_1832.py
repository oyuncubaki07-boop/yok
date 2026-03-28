# AÇIKLAMA: Bu fonksiyon, J.A.R.V.I.S.'in geçici notlar veya bilgileri hafızasında tutmasını sağlar. Bu sayede yapay zeka, kullanıcı isteklerini, bağlam bilgilerini veya hatırlaması gereken geçici verileri kaydedebilir, okuyabilir, listeleyebilir veya silebilir. Bu, J.A.R.V.I.S.'in kısa süreli hafıza ihtiyaçlarını karşılamak için tasarlanmıştır.

def manage_temporary_scratchpad(parameters=None, player=None, root=None):
    """
    J.A.R.V.I.S. için geçici notları yönetir.

    Parametreler:
        parameters (dict): Bir sözlük olmalıdır. Şu anahtarları içerebilir:
            - 'action' (str): Yapılacak işlem. 'add', 'get', 'list' veya 'clear' olabilir. (Zorunlu)
            - 'key' (str, isteğe bağlı): Notun benzersiz anahtarı. 'add', 'get' ve belirli bir notu silmek için 'clear' eylemleri için gereklidir.
            - 'value' (str, isteğe bağlı): Eklenecek notun içeriği. 'add' eylemi için gereklidir.
            - 'all' (bool, isteğe bağlı): 'clear' işlemi için tüm notları temizlemek istiyorsanız True olarak ayarlanır.

        player (object): Kullanıcı nesnesi (şu anki uygulamada kullanılmamaktadır).
        root (object): J.A.R.V.I.S. sisteminin kök nesnesi. Eğer mevcutsa ve üzerinde
                       '_scratchpad_notes' özelliği varsa, bu nesne üzerinde
                       geçici notlar saklanır ve farklı aksiyon çağrıları arasında
                       durumunu korur. Eğer root yoksa veya bu özellik tanımlı değilse,
                       fonksiyon kendi içinde statik bir hafıza kullanır.
    Dönüş Değeri:
        dict: İşlemin sonucunu ve ilgili mesajları içeren bir sözlük.
    """

    # Notlar için kullanılacak hafıza alanını belirle.
    # Eğer bir root nesnesi sağlanmışsa, notları root üzerinde saklamayı tercih et.
    if root is not None:
        if not hasattr(root, '_scratchpad_notes'):
            root._scratchpad_notes = {}
        scratchpad = root._scratchpad_notes
    else:
        # Eğer root nesnesi sağlanmamışsa, fonksiyon içinde statik bir sözlük kullan.
        # Bu, root nesnesi olmayan senaryolarda temel işlevsellik sağlar ve notların
        # aynı fonksiyon objesi çağrıları arasında kalıcı olmasını sağlar.
        if not hasattr(manage_temporary_scratchpad, '_internal_scratchpad_notes'):
            manage_temporary_scratchpad._internal_scratchpad_notes = {}
        scratchpad = manage_temporary_scratchpad._internal_scratchpad_notes
    
    # Parametre kontrolü
    if parameters is None or not isinstance(parameters, dict) or 'action' not in parameters:
        return {"success": False, "message": "Geçersiz veya eksik 'parameters' sözlüğü ya da 'action' parametresi."}

    action = parameters['action'].lower() # İşlemi küçük harfe çevir
    key = parameters.get('key')
    value = parameters.get('value')
    
    result = {"success": True, "action": action}

    if action == 'add':
        if not key or not value:
            return {"success": False, "message": "Anahtar ('key') ve değer ('value') 'add' işlemi için gereklidir."}
        scratchpad[key] = value
        result['message'] = f"'{key}' anahtarına not başarıyla eklendi."
        result['added_key'] = key
    elif action == 'get':
        if not key:
            return {"success": False, "message": "Anahtar ('key') 'get' işlemi için gereklidir."}
        if key in scratchpad:
            result['value'] = scratchpad[key]
            result['message'] = f"'{key}' anahtarına ait not alındı."
        else:
            result['success'] = False
            result['message'] = f"'{key}' anahtarına ait not bulunamadı."
    elif action == 'list':
        # Orijinal sözlüğü doğrudan döndürmek yerine bir kopyasını döndürerek
        # dışarıdan yapılabilecek değişiklikleri önleriz.
        result['notes'] = scratchpad.copy()
        result['message'] = f"{len(scratchpad)} adet not listelendi."
    elif action == 'clear':
        if parameters.get('all', False):
            initial_count = len(scratchpad)
            scratchpad.clear()
            result['message'] = f"{initial_count} adet not başarıyla temizlendi."
        elif key:
            if key in scratchpad:
                del scratchpad[key]
                result['message'] = f"'{key}' anahtarına ait not silindi."
            else:
                result['success'] = False
                result['message'] = f"'{key}' anahtarına ait not bulunamadı."
        else:
            return {"success": False, "message": "'clear' işlemi için 'key' veya 'all' parametresi eksik. Tümünü temizlemek için 'all': True kullanın."}
    else:
        return {"success": False, "message": f"Bilinmeyen eylem: '{action}'. Geçerli eylemler: 'add', 'get', 'list', 'clear'."}
        
    return result