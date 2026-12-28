Musab YILDIZ  - 250444014

# Ödev Soruları ve Cevaplar

## 1. `bind`, `listen` ve `accept` ne işe yarar?

`bind`, sunucunun hangi IP ve portu kullanacağını söyler. Bizim programda bunlar `127.0.0.1` ve `5000`. `listen`, sunucuyu bağlantı bekler hâle getirir. `accept` ise bir istemci bağlanana kadar bekler ve bağlantı gelince konuşmayı başlatır. Sunucudaki döngü sayesinde bir istemcinin işi bitince sıradakini bekler.

## 2. Sunucu kapalıyken istemciyi çalıştırırsak ne olur?

Sunucu çalışmıyorken `client.py` dosyasını çalıştırınca bağlantı kurulmadı. Ekranda “Sunucu bulunamadı. Önce server.py dosyasını çalıştır.” mesajı çıktı. Çünkü `127.0.0.1:5000` adresinde bağlantı bekleyen bir sunucu yoktu.

## 3. Sunucu ilk istemciyle konuşurken ikinci istemci bağlanırsa ne olur?

Sunucu aynı anda bir istemciyle ilgileniyor. İkinci istemciyi ilk işlem bitene kadar bekletiyor. Denemede önce ilk istemcide `7 + 5 = 12` sonucu çıktı. Ondan sonra ikinci istemci çalışıp `3 + 4 = 7` sonucunu aldı. Yani sunucu istemcilere sırayla hizmet verdi.