import cv2
import numpy as np
import os


def get_object_list(image_path):
    """
    Bir resmi analiz eder ve içindeki şekillerin bir listesini döndürür.
    Her şekil, tipi (type) ve merkez koordinatlarını (center) içerir.
    Ayrıca resim boyutlarını da döndürür.
    """
    image = cv2.imread(image_path)
    if image is None:
        print(f"Hata: '{image_path}' okunamadı.")
        return [], 0, 0

    # Resim boyutlarını al (Yükseklik, Genişlik)
    height, width = image.shape[:2]

    # Soru 1'deki standart analiz işlemleri
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blurred, 240, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    object_list = []

    for cnt in contours:
        if cv2.contourArea(cnt) < 100:
            continue

        # Şekil tipini bul (Soru 1'deki gibi)
        perimeter = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.03 * perimeter, True)
        corner_count = len(approx)

        shape_name = "other"
        if corner_count == 3:
            shape_name = "triangle"
        elif corner_count == 4:
            shape_name = "rectangle"
        elif corner_count > 7:
            shape_name = "circle"

        if shape_name == "other":
            continue

        # --- Soru 6 için Yeni Kısım: Merkez Noktayı Bulma ---
        # Geometrik şeklin merkezini (centroid) moment'leri kullanarak hesapla
        M = cv2.moments(cnt)

        # Sıfıra bölme hatasını engellemek için küçük bir değer ekle
        if M["m00"] > 1e-5:
            cx = int(M["m10"] / M["m00"])
            cy = int(M["m01"] / M["m00"])

            # Bulunan şekli listeye ekle
            object_list.append({
                "type": shape_name,
                "center": (cx, cy)
            })

    return object_list, height, width


def compare_and_score(path1, path2):
    """
    İki resmi karşılaştırır ve Soru 6'daki kurallara göre puanlar.
    """
    print("--- Soru 6: Konum Kontrolü ve Puanlama Başlatıldı ---")

    # 1. Her iki resimdeki nesne listelerini ve boyutları al
    list1, h1, w1 = get_object_list(path1)
    list2, h2, w2 = get_object_list(path2)

    if not list1 and not list2:
        print("Her iki resim de boş.")
        return 0

    # 2. Resim boyutları farklıysa karşılaştırma yapma
    if w1 != w2 or h1 != h2:
        print("HATA: Resim boyutları aynı değil. Karşılaştırma yapılamaz.")
        return 0

    print(f"Resim Boyutları: {w1}x{h1} piksel")

    # 3. %10'luk hata paylarını piksel cinsinden hesapla
    x_margin = w1 * 0.10
    y_margin = h1 * 0.10

    print(f"Hata Payı: X ekseni +/- {x_margin:.0f} piksel, Y ekseni +/- {y_margin:.0f} piksel")
    print(f"\nResim 1'de bulunanlar: {list1}")
    print(f"Resim 2'de bulunanlar: {list2}\n")

    score = 0
    # Resim 2'deki eşleşen nesnelerin tekrar kullanılmasını engellemek için
    used_list2_indices = set()

    # 4. Resim 1'deki her nesneyi, Resim 2'dekilerle karşılaştır
    for obj1 in list1:
        for i, obj2 in enumerate(list2):

            # Eğer Resim 2'deki bu nesne zaten başka biriyle eşleştiyse atla
            if i in used_list2_indices:
                continue

            # Kural 1: Nesne tipleri aynı mı? (örn. ikisi de 'triangle' mı?)
            if obj1["type"] == obj2["type"]:
                x1, y1 = obj1["center"]
                x2, y2 = obj2["center"]

                # Kural 2: X konumu hata payı içinde mi?
                x_match = (x1 - x_margin) <= x2 <= (x1 + x_margin)

                # Kural 3: Y konumu hata payı içinde mi?
                y_match = (y1 - y_margin) <= y2 <= (y1 + y_margin)

                if x_match and y_match:
                    print(f"  EŞLEŞME BULUNDU:")
                    print(f"    - Resim 1: {obj1['type']} @ {obj1['center']}")
                    print(f"    - Resim 2: {obj2['type']} @ {obj2['center']}")
                    score += 1
                    used_list2_indices.add(i)  # Bu nesneyi "kullanıldı" olarak işaretle
                    break  # Bu obj1 için aramayı bitir, sıradaki obj1'e geç

    return score


# --- ANA PROGRAM ---
if __name__ == "__main__":

    # Adım 1: "konum_resim1.png" ve "konum_resim2.png" dosyalarını
    #         talimatlara göre oluşturduğunuzdan emin olun.

    IMAGE_FILE_1 = "resim1.png"
    IMAGE_FILE_2 = "resim3.png"

    if not (os.path.exists(IMAGE_FILE_1) and os.path.exists(IMAGE_FILE_2)):
        print(f"Hata: '{IMAGE_FILE_1}' veya '{IMAGE_FILE_2}' dosyaları bulunamadı.")
        print("Lütfen Adım 1'deki test resimlerini oluşturun.")
    else:
        final_score = compare_and_score(IMAGE_FILE_1, IMAGE_FILE_2)

        print("\n--- Soru 6 FİNAL SONUÇ ---")
        print(f"Aynı tipte ve aynı konumda bulunan toplam nesne sayısı: {final_score}")