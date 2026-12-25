import cv2
import numpy as np


def analyze_and_draw_shapes(image_path, shape_to_draw="triangle"):
    """
    Bir resimdeki şekilleri analiz eder, sayar ve istenen şeklin konturlarını çizer.

    Args:
        image_path (str): Analiz edilecek .png dosyasının yolu.
        shape_to_draw (str): Konturları çizilecek şeklin adı (örn: "triangle").
    """

    # --- GÖRÜNTÜYÜ HAZIRLAMA ---

    # 1. Resmi oku
    image = cv2.imread(image_path)
    if image is None:
        print(f"Hata: '{image_path}' dosyası okunamadı. Dosya adını ve yolunu kontrol edin.")
        return

    # 2. Gri tonlamaya çevir
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 3. Gürültüyü azaltmak için hafifçe bulanıklaştır
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # 4. Eşikleme (Thresholding) - Bu adım, Soru 1'deki "Fark Operatörü" teorisinin
    # pratik uygulamasıdır. Beyaz (255) arka planı siyah (0) yapar,
    # siyah (0) çizgileri ise beyaz (255) yapar.
    # findContours, beyaz nesneleri siyah arka planda daha iyi bulur.
    _, thresh = cv2.threshold(blurred, 240, 255, cv2.THRESH_BINARY_INV)

    # --- KONTUR BULMA VE ANALİZ ETME ---

    # 5. Konturları (şekillerin dış hatlarını) bul
    # cv2.RETR_EXTERNAL: Sadece en dıştaki konturları alır.
    # cv2.CHAIN_APPROX_SIMPLE: Konturun sadece köşe noktalarını saklar.
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    print(f"Toplam {len(contours)} adet şekil bulundu.")

    # Soru 1: Şekil sayaçları için bir sözlük
    shape_counts = {
        "triangle": 0,
        "rectangle": 0,
        "circle": 0,
        "other": 0
    }

    # Soru 4: Sadece çizilecek şekillerin konturlarını tutan liste
    contours_to_draw = []

    # 6. Bulunan her bir kontur (şekil) üzerinde döngüye gir
    for cnt in contours:
        # Çok küçük (gürültü olabilecek) konturları atla
        if cv2.contourArea(cnt) < 100:
            continue

        # 7. Şekli tanılamak için köşe sayısını hesapla
        # cv2.approxPolyDP fonksiyonu ile konturu basitleştiririz.
        perimeter = cv2.arcLength(cnt, True)
        # 0.03 * perimeter: Hassasiyet. Bu değerle oynayarak daha iyi sonuç alabilirsiniz.
        approx = cv2.approxPolyDP(cnt, 0.03 * perimeter, True)

        corner_count = len(approx)
        shape_name = ""

        # 8. Köşe sayısına göre sınıflandır
        if corner_count == 3:
            shape_name = "triangle"
            shape_counts["triangle"] += 1

        elif corner_count == 4:
            shape_name = "rectangle"
            shape_counts["rectangle"] += 1

        elif corner_count > 7:  # 7'den fazla köşesi varsa "daire" olarak kabul et
            shape_name = "circle"
            shape_counts["circle"] += 1

        else:
            shape_name = "other"
            shape_counts["other"] += 1

        # Soru 4 için: Eğer bu şekil, çizmek istediğimiz şekil ise listeye ekle
        if shape_name == shape_to_draw:
            contours_to_draw.append(cnt)

    # --- SONUÇLARI GÖSTERME ---

    print("\n--- Soru 1: Şekil Sayma Sonuçları ---")
    print(f"Tespit edilen şekil dökümü:")
    for shape, count in shape_counts.items():
        print(f"  - {shape.capitalize()}: {count} adet")

    print(f"\nİstenen '{shape_to_draw}' şeklinden {shape_counts[shape_to_draw]} adet bulundu.")

    # --- Soru 4: Konturları Çizme ---

    if contours_to_draw:
        # Orijinal resimle aynı boyutta, boş (siyah) bir tuval oluştur
        contour_image = np.zeros_like(image)

        # Sadece `contours_to_draw` listesindeki şekilleri bu tuvale çiz
        # -1: Listedeki tüm konturları çiz
        # (0, 255, 0): Yeşil renk (BGR formatında)
        # 3: Çizgi kalınlığı
        cv2.drawContours(contour_image, contours_to_draw, -1, (0, 255, 0), 3)

        output_filename = f"konturlar_{shape_to_draw}.png"
        cv2.imwrite(output_filename, contour_image)

        print(f"\n--- Soru 4: Kontur Çizme Sonucu ---")
        print(f"'{shape_to_draw}' şeklinin konturları '{output_filename}' dosyasına kaydedildi.")
    else:
        print(f"\n--- Soru 4: Kontur Çizme Sonucu ---")
        print(f"Çizilmek istenen '{shape_to_draw}' şeklinden hiç bulunamadı.")


# --- PROGRAMI ÇALIŞTIR ---
if __name__ == "__main__":
    # Analiz edilecek resim dosyası
    INPUT_IMAGE = "resim4.png"

    # Soru 4 için hangi şeklin konturları çizilsin?
    # "triangle", "rectangle" veya "circle" yazabilirsiniz.
    SHAPE_TO_FOCUS = "rectangle"

    analyze_and_draw_shapes(INPUT_IMAGE, SHAPE_TO_FOCUS)