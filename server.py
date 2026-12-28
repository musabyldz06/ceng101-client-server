# socket, iki programın ağ üzerinden konuşmasını sağlar.
import socket

# 127.0.0.1 bu bilgisayarın kendisini, 5000 ise bağlantı kapısını gösterir.
IP = "127.0.0.1"
PORT = 5000

# Sunucu soketini oluştur ve adresi ayarla.
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sunucu:
    sunucu.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sunucu.bind((IP, PORT))
    sunucu.listen()
    print(f"Sunucu {IP}:{PORT} adresinde dinliyor...")

    # Sunucu açık kaldığı sürece istemcileri sırayla kabul et.
    while True:
        baglanti, adres = sunucu.accept()
        print(f"Bağlantı geldi: {adres}")

        # Bu bağlantıyla iş bitince bağlantıyı kapat.
        with baglanti:
            # İstemciden gelen yazıyı satır satır okuyabilmek için dosya benzeri araç.
            with baglanti.makefile("r", encoding="utf-8") as okuyucu:
                try:
                    # İstemciye mesaj gönderirken sonuna satır sonu ekle.
                    baglanti.sendall("Toplama sunucusuna hoş geldiniz!\n".encode("utf-8"))
                    baglanti.sendall("Lütfen birinci sayıyı girin:\n".encode("utf-8"))
                    birinci = okuyucu.readline().strip()

                    baglanti.sendall("Lütfen ikinci sayıyı girin:\n".encode("utf-8"))
                    ikinci = okuyucu.readline().strip()

                    # Sayıları dönüştür ve toplama işlemini sunucu tarafında yap.
                    toplam = int(birinci) + int(ikinci)
                    cevap = f"Sonuç: {birinci} + {ikinci} = {toplam}\n"
                    baglanti.sendall(cevap.encode("utf-8"))
                    print(cevap.strip())

                except ValueError:
                    # Kullanıcı tam sayı yerine başka bir şey yazarsa açıklama yolla.
                    baglanti.sendall("Hata: Lütfen tam sayı girin.\n".encode("utf-8"))
                except OSError:
                    # İstemci işlem sürerken kapanırsa sunucu çalışmaya devam etsin.
                    print("İstemci bağlantısı beklenmedik şekilde kapandı.")

        print("İstemci bağlantısı kapatıldı.")
