import cv2
import numpy as np
import os


def find_common_objects(image_path1, image_path2, min_matches=10):
    print(f"--- Soru 5: Ortak Nesne Tespiti Başlatıldı ---")
    print(f"Resim 1: {image_path1}")
    print(f"Resim 2: {image_path2}")

    img1 = cv2.imread(image_path1)
    img2 = cv2.imread(image_path2)

    if img1 is None:
        print(f"Hata: '{image_path1}' dosyası okunamadı.")
        return False
    if img2 is None:
        print(f"Hata: '{image_path2}' dosyası okunamadı.")
        return False

    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    orb = cv2.ORB_create(500)

    kp1, des1 = orb.detectAndCompute(gray1, None)
    kp2, des2 = orb.detectAndCompute(gray2, None)

    if des1 is None or des2 is None or len(des1) < min_matches or len(des2) < min_matches:
        print("Yeterli anahtar nokta veya tanımlayıcı bulunamadı. Ortak nesne yok.")
        return False

    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

    matches = bf.match(des1, des2)

    matches = sorted(matches, key=lambda x: x.distance)
    good_matches = [m for m in matches if m.distance < 75]

    if len(good_matches) > min_matches:
        print(f"-> {len(good_matches)} adet iyi eşleşme bulundu. Ortak nesneler var gibi görünüyor!")
        img_matches = cv2.drawMatches(img1, kp1, img2, kp2, good_matches[:50], None,
                                      flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)

        output_filename = "ortak_nesne_eslesmeleri.png"
        cv2.imwrite(output_filename, img_matches)
        print(f"Eşleşmeler '{output_filename}' dosyasına kaydedildi. (İlk 50 iyi eşleşme gösterilmiştir.)")

        return True
    else:
        print(f"-> Yeterli eşleşme bulunamadı ({len(good_matches)} < {min_matches}). Ortak nesne yok.")
        return False


if __name__ == "__main__":

    IMAGE_FILE_1 = "resim2.png"
    IMAGE_FILE_2 = "resim3.png"

    MINIMUM_MATCHES_THRESHOLD = 10

    if find_common_objects(IMAGE_FILE_1, IMAGE_FILE_2, MINIMUM_MATCHES_THRESHOLD):
        print("\nSonuç: İki resimde ortak nesneler başarıyla tespit edildi.")
    else:
        print("\nSonuç: İki resimde belirgin ortak nesne bulunamadı.")