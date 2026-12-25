import heapq
from collections import Counter
import os


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq

def generate_codes(node, codes_map, current_code=""):
    if node is None:
        return

    if node.char is not None:
        if not current_code:
            codes_map[node.char] = "0"
        else:
            codes_map[node.char] = current_code
        return

    generate_codes(node.left, codes_map, current_code + "0")
    generate_codes(node.right, codes_map, current_code + "1")


def encode(data, codes_map):
    """Orijinal metni Huffman kodlarına çevirir."""
    encoded_data = ""
    for char in data:
        encoded_data += codes_map[char]
    return encoded_data


def decode(encoded_data, root_node):
    """Sıkıştırılmış bit dizisini Huffman ağacını kullanarak çözer."""
    decoded_data = ""
    current_node = root_node

    if current_node.left is None and current_node.right is None:
        for _ in encoded_data:
            decoded_data += current_node.char
        return decoded_data

    for bit in encoded_data:
        if bit == '0':
            current_node = current_node.left
        else:
            current_node = current_node.right

        if current_node.char is not None:
            decoded_data += current_node.char
            current_node = root_node

    return decoded_data


def main():
    print("--- Soru 7: Huffman Algoritması Başlatıldı ---")

    data_string = "AAAAAAAAAAAAAAAABBBBBBCCCCDDDE"
    filename = "1.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(data_string)

    with open(filename, "r", encoding="utf-8") as f:
        data = f.read()

    print(f"'{filename}' dosyasından okunan veri: {data}\n")

    freq_map = Counter(data)
    print("Harf Frekansları:")
    print(dict(freq_map), "\n")
    priority_queue = [Node(char, freq) for char, freq in freq_map.items()]
    heapq.heapify(priority_queue)

    while len(priority_queue) > 1:
        left_child = heapq.heappop(priority_queue)
        right_child = heapq.heappop(priority_queue)

        merged_node = Node(None, left_child.freq + right_child.freq)
        merged_node.left = left_child
        merged_node.right = right_child

        heapq.heappush(priority_queue, merged_node)

    huffman_root = priority_queue[0]

    codes_map = {}
    generate_codes(huffman_root, codes_map)
    print("Oluşturulan Huffman Kodları:")
    print(codes_map, "\n")

    encoded_data = encode(data, codes_map)
    print("Sıkıştırılmış Veri (Bit Dizisi):")
    print(encoded_data, "\n")


    original_size_bits = len(data) * 8
    compressed_size_bits = len(encoded_data)

    if original_size_bits > 0:
        reduction_percentage = (1 - (compressed_size_bits / original_size_bits)) * 100
    else:
        reduction_percentage = 0.0

    print("--- Dosya Boyutu Analizi ---")
    print(f"Orijinal Boyut     : {len(data)} karakter * 8 bit = {original_size_bits} bit")
    print(f"Sıkıştırılmış Boyut: {compressed_size_bits} bit")
    print(f"Dosya Boyutu Azalma Oranı: %{reduction_percentage:.2f}\n")

    decoded_data = decode(encoded_data, huffman_root)
    print("Sıkıştırılmış Veriden Geri Açılan (Decoded) Veri:")
    print(decoded_data, "\n")

    print("--- Doğrulama Testi ---")
    if data == decoded_data:
        print("SONUÇ: BAŞARILI!")
        print("Orijinal veri ile açılan veri birebir aynı.")
    else:
        print("SONUÇ: BAŞARISIZ!")
        print("Veri açma işleminde hata oluştu.")


if __name__ == "__main__":
    main()