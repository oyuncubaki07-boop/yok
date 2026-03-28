import os
import sys

# AÇIKLAMA: Bu fonksiyon, verilen Python kodunu kullanarak yeni bir aksiyon dosyası oluşturur ve 'actions' klasörüne kaydeder.
# Bu sayede J.A.R.V.I.S. çalışma zamanında yeni yetenekler kazanabilir veya mevcut yeteneklerini genişletebilir.
# Oluşturulan aksiyon, belirtilen 'name' ile çağrılabilir olacaktır.
def yeni_aksiyon_ekle(parameters=None, player=None, root=None):
    """
    Yeni bir aksiyon dosyası oluşturur ve 'actions' klasörüne kaydeder.

    Parameters:
        parameters (dict): Yeni aksiyonun detaylarını içeren bir sözlük.
                           Gereklilikler:
                           - 'name' (str): Yeni aksiyonun adı (ve dosya adı).
                           - 'code' (str): Yeni aksiyon fonksiyonunun tam Python kodu.
                                           Bu kod, J.A.R.V.I.S. aksiyonlarının standart imzasına uymalıdır:
                                           `def aksiyon_adi(parameters=None, player=None, root=None):`
                           Opsiyonel:
                           - 'description' (str): Aksiyonun kısa açıklaması.
        player (object): Aksiyonu çağıran oyuncu veya kullanıcı nesnesi (kullanılmıyor).
        root (object): J.A.R.V.I.S. sisteminin kök nesnesi. Bu nesnenin
                       `actions` klasörünün yolunu belirlemek için kullanılacak ve
                       varsa `reload_actions()` metodunu çağırarak yeni aksiyonu
                       dinamik olarak yüklemesi sağlanacaktır.

    Returns:
        dict: İşlemin sonucunu ve durumunu içeren bir sözlük.
              Örnek: {"status": "success", "message": "Aksiyon başarıyla eklendi."}
    """
    if not parameters:
        return {"status": "error", "message": "Parametreler eksik. 'name' ve 'code' gerekli."}

    action_name = parameters.get('name')
    action_code = parameters.get('code')
    action_description = parameters.get('description', 'Dinamik olarak eklenmiş yeni bir aksiyon.')

    if not action_name or not action_code:
        return {"status": "error", "message": "Eksik parametreler. 'name' ve 'code' alanları zorunludur."}

    # 'actions' klasörünün yolunu belirle.
    # Eğer 'root' nesnesi varsa ve bir 'base_dir' veya benzeri bir özelliği varsa kullan.
    # Yoksa, mevcut çalışma dizinini varsayalım.
    if root and hasattr(root, 'base_dir'):
        actions_dir = os.path.join(root.base_dir, 'actions')
    else:
        # Bu genellikle J.A.R.V.I.S. ana dizinidir.
        actions_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'actions')
        # Alternatif olarak: actions_dir = os.path.join(os.getcwd(), 'actions')
        # Ancak __file__ tabanlı yaklaşım daha taşınabilirdir.

    # Klasör yoksa oluştur
    if not os.path.exists(actions_dir):
        try:
            os.makedirs(actions_dir)
        except OSError as e:
            return {"status": "error", "message": f"Actions klasörü oluşturulamadı: {e}"}

    file_path = os.path.join(actions_dir, f"{action_name}.py")

    # Güvenlik kontrolü ve mevcut dosyanın üzerine yazma davranışı
    # Gerçek bir sistemde, kullanıcıya sorma veya versiyonlama gibi mekanizmalar eklenebilir.
    # Bu örnekte, doğrudan üzerine yazılıyor.

    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            # Oluşturulan dosyanın başına açıklama ve J.A.R.V.I.S. kimliği ekleyelim.
            f.write(f"# Bu dosya, J.A.R.V.I.S. tarafından '{action_name}' aksiyonu olarak dinamik olarak oluşturulmuştur.\n")
            f.write(f"# Açıklama: {action_description}\n\n")
            f.write(action_code)
            f.write("\n") # Dosyanın sonunda bir boş satır olması iyi bir pratiktir.
        
        # J.A.R.V.I.S. sisteminin, yeni aksiyonu tanıması için bir mekanizmayı tetiklemesi gerekebilir.
        # Eğer 'root' nesnesinde 'reload_actions' adında bir metot varsa, onu çağıralım.
        if root and hasattr(root, 'reload_actions') and callable(root.reload_actions):
            try:
                root.reload_actions()
                return {"status": "success", "message": f"'{action_name}' aksiyonu başarıyla eklendi ve sistem yeniden yüklendi."}
            except Exception as e:
                return {"status": "success", "message": f"'{action_name}' aksiyonu eklendi ancak yeniden yükleme hatası oluştu: {e}. Sistemin manuel olarak yeniden başlatılması gerekebilir."}
        else:
            return {"status": "success", "message": f"'{action_name}' aksiyonu başarıyla eklendi. Etkinleşmesi için J.A.R.V.I.S. sisteminin manuel olarak yeniden yüklenmesi gerekebilir."}

    except IOError as e:
        return {"status": "error", "message": f"Dosya yazma hatası: {e}. Aksiyon oluşturulamadı."}
    except Exception as e:
        return {"status": "error", "message": f"Beklenmeyen bir hata oluştu: {e}. Aksiyon oluşturulamadı."}