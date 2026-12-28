Musab YILDIZ  - 250444014

# Ödev Soruları ve Cevaplar

## 1. Sunucu tarafında `bind`, `listen` ve `accept` ne işe yarar?

`bind`, sunucunun hangi IP adresini ve portu kullanacağını belirler. Bu projede adres `127.0.0.1`, port `5000` olarak ayarlanmıştır. `listen`, sunucuyu istemci bağlantısı bekler duruma getirir. `accept`, bir istemci bağlanana kadar bekler ve bağlantı gelince o istemciyle konuşmak için bağlantıyı kabul eder. Sunucudaki `while True` döngüsü, bir istemcinin işi bittikten sonra yeniden `accept` çağırarak sıradaki istemciyi bekler.

## 2. İstemci sunucu çalışmıyorken bağlanmaya çalışırsa ne olur?

Sunucu kapalıyken `client.py` dosyasını çalıştırdım. Bağlantı kurulamadı ve istemci şu mesajı gösterdi: `Sunucu bulunamadı. Önce server.py dosyasını çalıştır.` Bunun nedeni istemcinin bağlanabileceği bir sunucu programının o anda `127.0.0.1:5000` adresinde dinlememesidir. İstemci bu bağlantı reddi durumunu yakalayıp anlaşılır bir mesaj yazdırır.

## 3. Sunucu bir istemciyle konuşurken ikinci istemci bağlanmaya çalışırsa ne olur?

İlk istemci sayıları girerken ikinci istemciyi başlattım. Sunucu aynı anda yalnızca bir istemciyle konuştuğu için ikinci istemci hemen işlem yapmadı; ilk istemcinin işlemi tamamlanınca sunucu ikinci istemciyi kabul etti. Denemede ilk istemcide `7 + 5 = 12`, ardından ikinci istemcide `3 + 4 = 7` sonucu görüntülendi. Bu, sunucunun istemcilere aynı anda değil sırayla hizmet verdiğini gösterir.