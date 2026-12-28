# socket, sunucuya ağ üzerinden bağlanmayı sağlar.
import socket

# Bu değerler server.py dosyasındakiyle aynı olmalı.
IP = "127.0.0.1"
PORT = 5000


def sunucudan_oku(okuyucu):
    """Sunucudan bir satır alıp ekrana yazar."""
    print("Sunucu:", okuyucu.readline().strip())


def sayi_gonder(istemci):
    """Kullanıcıdan yazı alıp sunucuya yollar."""
    sayi = input("> ")
    istemci.sendall((sayi + "\n").encode("utf-8"))


try:
    # İstemci soketini oluştur ve sunucuya bağlan.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as istemci:
        istemci.connect((IP, PORT))
        print("Sunucuya bağlanıldı.")

        # Sunucudan gelen mesajları satır satır okuyabilmek için kullanılır.
        with istemci.makefile("r", encoding="utf-8") as okuyucu:
            sunucudan_oku(okuyucu)  # Karşılama mesajı
            sunucudan_oku(okuyucu)  # Birinci sayı istemi
            sayi_gonder(istemci)    # Birinci sayıyı sunucuya yolla
            sunucudan_oku(okuyucu)  # İkinci sayı istemi
            sayi_gonder(istemci)    # İkinci sayıyı sunucuya yolla
            sunucudan_oku(okuyucu)  # Sunucunun hesapladığı sonucu göster

        print("Bağlantı kapatıldı.")

except ConnectionRefusedError:
    # Bu hata genelde sunucu çalışmıyorsa oluşur.
    print("Sunucu bulunamadı. Önce server.py dosyasını çalıştır.")
