import cv2
import numpy as np
import os

GROUND_TRUTH = {
    "resim1.png": {"triangle": 1, "rectangle": 3, "circle": 1},
    "resim2.png": {"triangle": 3, "rectangle": 3, "circle": 2},
    "resim3.png": {"triangle": 3, "rectangle": 3, "circle": 1},
    "resim4.png": {"triangle": 3, "rectangle": 3, "circle": 2},
    "resim5.png": {"triangle": 3, "rectangle": 3, "circle": 1}
}

def get_shape_counts(image_path):
    """
    Bir resim dosyasını analiz eder ve şekil sayılarını içeren bir
    sözlük (dictionary) döndürür.
    """
    image = cv2.imread(image_path)
    if image is None:
        print(f"Hata: '{image_path}' okunamadı.")
        return {"triangle": 0, "rectangle": 0, "circle": 0, "other": 0}

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blurred, 240, 255, cv2.THRESH_BINARY_INV)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    shape_counts = {"triangle": 0, "rectangle": 0, "circle": 0, "other": 0}

    for cnt in contours:
        if cv2.contourArea(cnt) < 100:
            continue

        perimeter = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.03 * perimeter, True)
        corner_count = len(approx)

        if corner_count == 3:
            shape_counts["triangle"] += 1
        elif corner_count == 4:
            shape_counts["rectangle"] += 1
        elif corner_count > 7:
            shape_counts["circle"] += 1
        else:
            shape_counts["other"] += 1

    return shape_counts


def calculate_success_rate():
    total_actual_shapes = 0
    total_correctly_identified = 0

    print("--- BAŞARI ORANI TESTİ BAŞLATILIYOR ---")

    for image_file, true_counts in GROUND_TRUTH.items():
        print(f"\nDosya test ediliyor: {image_file}")

        if not os.path.exists(image_file):
            print(f"  HATA: '{image_file}' dosyası bulunamadı. Bu dosya atlanıyor.")
            continue

        program_counts = get_shape_counts(image_file)

        print(f"  Gerçek Sayılar: {true_counts}")
        print(f"  Program Sonucu: {program_counts}")

        true_tri = true_counts.get("triangle", 0)
        true_rect = true_counts.get("rectangle", 0)
        true_circ = true_counts.get("circle", 0)
        total_actual_shapes += true_tri + true_rect + true_circ

        prog_tri = program_counts.get("triangle", 0)
        prog_rect = program_counts.get("rectangle", 0)
        prog_circ = program_counts.get("circle", 0)

        correct_tri = min(true_tri, prog_tri)
        correct_rect = min(true_rect, prog_rect)
        correct_circ = min(true_circ, prog_circ)

        total_correctly_identified += correct_tri + correct_rect + correct_circ


    print("\n--- TEST SONA ERDİ: GENEL RAPOR ---")

    if total_actual_shapes == 0:
        if total_correctly_identified == 0:
            success_rate = 100.0
        else:
            success_rate = 0.0
    else:
        success_rate = (total_correctly_identified / total_actual_shapes) * 100

    print(f"Tüm resimlerdeki toplam gerçek şekil sayısı: {total_actual_shapes}")
    print(f"Programın doğru tespit ettiği toplam şekil: {total_correctly_identified}")
    print(f"\nGenel Başarı Oranı: %{success_rate:.2f}")

if __name__ == "__main__":
    calculate_success_rate()