# Python Temel Görüntü İşleme

Bu depo OpenCV ve temel Python kütüphaneleri ile hazırlanmış görüntü işleme, şekil analizi, nesne eşleştirme, Huffman kodlama ve küme bağıntıları alıştırmalarını içerir.

## Dosya İçerikleri

- `goruntu_isleme.py` varsayılan web kamerasını açıp görüntüyü ekranda gösterir ve `q` tuşuna basınca kapatır.
- `yeni_goruntu_isleme.py` `resim1.png` dosyasını gri tonlamalı okuyup ekranda gösterir ve `copy.png` olarak kaydeder.
- `soru_1-4.py` görüntüdeki üçgen, dörtgen ve daireleri kontur analiziyle sayar, seçilen şeklin konturlarını yeşil renkle yeni bir dosyaya çizer.
- `gui_analiz.py` Tkinter ve Pillow kullanarak masaüstü arayüz üzerinden resim yükleme, şekil sayma ve seçili şeklin konturlarını kaydetme işlevlerini sunar.
- `ortak_nesne_bul.py` ORB anahtar noktaları ve BFMatcher ile iki görüntü arasındaki ortak nesneleri eşleştirip çıktıyı `ortak_nesne_eslesmeleri.png` dosyasına kaydeder.
- `konum_kontrol.py` iki görüntüdeki aynı tip şekillerin merkez noktalarını yüzde 10 toleransla karşılaştırıp eşleşen nesne sayısını hesaplar.
- `test_basari.py` `resim1.png` ile `resim5.png` arasındaki beklenen şekil sayılarını program çıktısıyla karşılaştırıp genel başarı oranını yazar.
- `huffman.py` `1.txt` dosyası üzerinden Huffman ağacı kurar, veriyi kodlayıp geri açar ve bit cinsinden sıkıştırma oranını raporlar.
- `kume_analizi.py` dört elemanlı bir küme üzerinde rastgele üretilen bağıntının refleksif, simetrik, denklik kapanışlarını ve denklik sınıflarını bulur.
- `1.txt` Huffman örneğinde kullanılan kısa metin verisidir.
- `qodana.yaml` JetBrains Qodana kod analizi yapılandırmasıdır.

## Gereksinimler ve Kurulum

Python 3 ve aşağıdaki paketlerin kurulu olması gerekir. `tkinter` çoğu Python kurulumunda standart olarak gelir.

```bash
pip install opencv-python numpy pillow
```

## Çalıştırma

Her betik doğrudan terminalden çalıştırılabilir. Örneğin arayüz uygulamasını başlatmak için aşağıdaki komut kullanılır.

```bash
python gui_analiz.py
```

## Notlar

- `soru_1-4.py`, `ortak_nesne_bul.py`, `konum_kontrol.py`, `test_basari.py` ve `yeni_goruntu_isleme.py` betikleri örnek `resim1.png` ile `resim5.png` dosyalarını bekler. Bu görseller depoda yer almadığı için çalıştırmadan önce aynı klasöre eklenmeleri gerekir.
- `huffman.py` çalıştırıldığında mevcut `1.txt` dosyasının içeriğini kendi tanımladığı örnek metinle üzerine yazar.
