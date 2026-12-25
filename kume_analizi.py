import random


def print_relation(name, relation):
    """Bağıntıyı daha okunaklı yazdırmak için yardımcı fonksiyon."""
    print(f"\n--- {name} ---")
    if not relation:
        print("Boş Küme")
        return
    # Sıralı yazdırarak daha kolay takip edilmesini sağla
    sorted_relation = sorted(list(relation))
    print(f"Eleman Sayısı: {len(sorted_relation)}")
    print(sorted_relation)


# --- 1. Refleksif Kapanış ---
def find_reflexive_closure(R, A):
    """
    R bağıntısının A kümesi üzerindeki refleksif kapanışını bulur.
    R'ye tüm (a, a) elemanlarını (eğer yoksa) ekler.
    R_r = R U {(a, a) | a ∈ A}
    """
    R_r = R.copy()  # Orijinal R'yi bozmamak için kopyala
    for a in A:
        R_r.add((a, a))
    return R_r


# --- 2. Simetrik Kapanış ---
def find_symmetric_closure(R):
    """
    R bağıntısının simetrik kapanışını bulur.
    Her (a, b) için (b, a)'yı da ekler.
    R_s = R U R⁻¹ (R'nin tersi)
    """
    R_s = R.copy()
    for (a, b) in R:
        R_s.add((b, a))
    return R_s


# --- 3. Geçişli Kapanış (Transitive Closure) ---
def find_transitive_closure(R):
    """
    R bağıntısının geçişli kapanışını bulur (Warshall Algoritması mantığı).
    Eğer (a, b) ve (b, c) varsa, (a, c)'yi de ekler.
    Bu işlem, yeni bir eleman eklenmeyene kadar tekrarlanır.
    """
    R_t = R.copy()
    while True:
        new_pairs = set()
        for (a, b) in R_t:
            for (c, d) in R_t:
                if b == c:  # (a, b) ve (b, d) bulundu -> (a, d) eklenmeli
                    if (a, d) not in R_t:
                        new_pairs.add((a, d))

        if not new_pairs:  # Eklenecek yeni ikili kalmadıysa döngüyü kır
            break

        R_t.update(new_pairs)  # Bulunan yeni ikilileri ana kümeye ekle
    return R_t


# --- 4. Eşitlik (Denklik) Kapanışı ---
def find_equivalence_closure(R, A):
    """
    R'yi bir denklik bağıntısı yapmak için gereken en küçük bağıntı (R*).
    Önce refleksif ve simetrik kapanışı alır, sonra bu sonucun
    geçişli kapanışını alır.
    R* = t(s(r(R)))
    """
    # Adım 1: Refleksif yap
    R_rs = find_reflexive_closure(R, A)
    # Adım 2: Simetrik yap
    R_rs = find_symmetric_closure(R_rs)
    # Adım 3: Geçişli yap
    R_star = find_transitive_closure(R_rs)
    return R_star


# --- 5. Eşitlik Sınıflarını Bulma ---
def find_equivalence_classes(R_star, A):
    """
    Bir denklik bağıntısı (R*) ve temel küme (A) üzerinden
    denklik sınıflarını bulur.
    [a] = {b ∈ A | (a, b) ∈ R*}
    """
    classes = {}  # Sınıfları saklamak için sözlük
    processed_elements = set()  # Zaten bir sınıfa eklenmiş elemanlar

    for a in A:
        if a in processed_elements:
            continue  # Bu eleman zaten başka bir sınıfın parçası, atla

        # 'a' elemanının sınıfını bul
        # 'a' ile ilişkili tüm 'b' elemanlarını R*'dan bul
        current_class = set()
        for (x, y) in R_star:
            if x == a:
                current_class.add(y)

        # Bulunan sınıfı ve işlenen elemanları kaydet
        # 'frozenset' kullanıyoruz çünkü sözlük anahtarları (key)
        # değiştirilemez (immutable) olmalıdır.
        class_key = frozenset(current_class)
        classes[class_key] = current_class
        processed_elements.update(current_class)

    # Sözlükteki değerleri (sınıfları) liste olarak döndür
    return list(classes.values())


# --- ANA PROGRAM ---
if __name__ == "__main__":
    print("--- Soru 8: Küme Analizi ve Kapanışlar Başlatıldı ---")

    # 1. Temel Kümeyi ve Rastgele Bağıntıyı Oluştur
    A = {1, 2, 3, 4}  # Temel kümemiz

    # A x A üzerinde rastgele bir bağıntı R oluştur (max 5 ikili)
    R = set()
    for _ in range(5):  # 5 adet rastgele ikili oluştur
        a = random.choice(list(A))
        b = random.choice(list(A))
        R.add((a, b))

    print(f"Temel Küme A = {A}")
    print_relation("Oluşturulan Rastgele Bağıntı (R)", R)

    # 2. Refleksif Kapanışı Bul
    R_r = find_reflexive_closure(R, A)
    print_relation("Refleksif Kapanış (R_r)", R_r)

    # 3. Simetrik Kapanışı Bul
    R_s = find_symmetric_closure(R)
    print_relation("Simetrik Kapanış (R_s)", R_s)

    # 4. Eşitlik Sınıfları için önce Denklik Kapanışını (R*) Bul
    # (Bu R_r, R_s ve R_t'nin birleşimidir)
    R_star = find_equivalence_closure(R, A)
    print_relation("Denklik Kapanışı (R*)", R_star)

    # 5. Eşitlik Sınıflarını Bul
    eq_classes = find_equivalence_classes(R_star, A)
    print("\n--- Eşitlik (Denklik) Sınıfları ---")
    if not eq_classes:
        print("Boş Küme")
    else:
        print(f"Toplam {len(eq_classes)} adet sınıf bulundu:")
        for i, eq_class in enumerate(eq_classes):
            print(f"  Sınıf {i + 1}: {eq_class}")