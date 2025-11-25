# Mbox E-posta Ayıklayıcı

Bu araç, `Gönderilenler.mbox` dosyasındaki e-postaları tarayarak, gönderilen kişilerin e-posta adreslerini ayıklar ve bir metin dosyasına kaydeder.

## Gereksinimler

- Python 3.x yüklü olmalıdır.
- Ekstra bir kütüphane kurulumuna gerek yoktur (standart kütüphaneler kullanılır).

## Kurulum ve Hazırlık

1. Bu klasördeki dosyaları bilgisayarınıza indirin.
2. İşlenecek olan `.mbox` dosyasının adının **`Gönderilenler.mbox`** olduğundan ve script (`extract_mbox.py`) ile aynı klasörde bulunduğundan emin olun.

## Kullanım

1. Bir terminal veya komut satırı penceresi açın.
2. Bu klasörün bulunduğu dizine gidin.
3. Aşağıdaki komutu çalıştırın:

```bash
python extract_mbox.py
```

## Çıktı

Program çalışmayı bitirdiğinde, aynı klasörde **`mail.txt`** adında bir dosya oluşturulacaktır. Bu dosya, mbox dosyasından ayıklanan e-posta adreslerini içerir.
