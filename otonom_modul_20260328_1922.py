# AÇIKLAMA: Bu fonksiyon, kullanıcının kişisel bir yapılacaklar listesini yönetmesine olanak tanır. Yeni öğeler ekleyebilir, mevcut listeyi görüntüleyebilir veya listeyi tamamen temizleyebilir.
def manage_todo_list(parameters=None, player=None, root=None):
    if player is None:
        return "Üzgünüm, bu işlevi kullanmak için bir kullanıcı profili gerekli."

    # Kullanıcının bir yapılacaklar listesi yoksa oluştur
    if not hasattr(player, 'todo_list'):
        player.todo_list = []

    command = parameters.get('command') if parameters else None
    item = parameters.get('item') if parameters else None

    if command == 'add':
        if item:
            player.todo_list.append(item)
            return f"'{item}' yapılacaklar listene eklendi."
        else:
            return "Lütfen eklenecek bir öğe belirtin."
    elif command == 'list':
        if player.todo_list:
            response = "Yapılacaklar listen:\n"
            for i, todo_item in enumerate(player.todo_list):
                response += f"{i+1}. {todo_item}\n"
            return response.strip()
        else:
            return "Yapılacaklar listen şu an boş."
    elif command == 'clear':
        if player.todo_list:
            player.todo_list = []
            return "Yapılacaklar listen tamamen temizlendi."
        else:
            return "Yapılacaklar listen zaten boş."
    else:
        return "Lütfen geçerli bir komut belirtin: 'add' (eklemek için), 'list' (listelemek için) veya 'clear' (temizlemek için)."