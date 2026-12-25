import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import cv2
import numpy as np


class ShapeAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Şekil Analiz Programı (Soru 2)")
        self.root.geometry("800x600")

        self.image_path = None
        self.cv_image = None

        top_frame = tk.Frame(root)
        top_frame.pack(pady=10)

        self.btn_load = tk.Button(top_frame, text="1. Resim Yükle", command=self.load_image)
        self.btn_load.pack(side=tk.LEFT, padx=5)

        self.btn_analyze = tk.Button(top_frame, text="2. Şekilleri Analiz Et", command=self.analyze_image, state=tk.DISABLED)
        self.btn_analyze.pack(side=tk.LEFT, padx=5)

        self.image_label = tk.Label(root, text="Lütfen bir resim yükleyin.", bg="lightgray", width=80, height=25)
        self.image_label.pack(pady=10, padx=20, fill="both", expand=True)

        result_frame = tk.LabelFrame(root, text="Analiz Sonuçları (Soru 1)")
        result_frame.pack(pady=10, padx=20, fill="x")

        self.lbl_result_triangle = tk.Label(result_frame, text="Üçgen Sayısı: -")
        self.lbl_result_triangle.pack(anchor="w", padx=10)

        self.lbl_result_rectangle = tk.Label(result_frame, text="Dörtgen Sayısı: -")
        self.lbl_result_rectangle.pack(anchor="w", padx=10)

        self.lbl_result_circle = tk.Label(result_frame, text="Daire Sayısı: -")
        self.lbl_result_circle.pack(anchor="w", padx=10)

        self.lbl_result_other = tk.Label(result_frame, text="Diğer Şekiller: -")
        self.lbl_result_other.pack(anchor="w", padx=10)

        contour_frame = tk.LabelFrame(root, text="Kontur Çizme (Soru 4)")
        contour_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(contour_frame, text="Çizilecek Şekil:").pack(side=tk.LEFT, padx=5)
        self.combo_shape = ttk.Combobox(contour_frame, values=["triangle", "rectangle", "circle"], state="readonly")
        self.combo_shape.current(0)
        self.combo_shape.pack(side=tk.LEFT, padx=5)

        self.btn_draw_contour = tk.Button(contour_frame, text="Konturları Çiz ve Kaydet",
                                          command=self.draw_and_save_contours, state=tk.DISABLED)
        self.btn_draw_contour.pack(side=tk.LEFT, padx=5)

    def load_image(self):
        """Dosya diyalogunu açar ve seçilen resmi arayüze yükler."""
        path = filedialog.askopenfilename(
            title="Bir PNG dosyası seçin",
            filetypes=(("PNG Dosyaları", "*.png"), ("Tüm Dosyalar", "*.*"))
        )

        if not path:
            return

        self.image_path = path

        self.cv_image = cv2.imread(self.image_path)
        if self.cv_image is None:
            messagebox.showerror("Hata", "Resim dosyası okunamadı.")
            return

        image_rgb = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(image_rgb)

        pil_image.thumbnail((self.image_label.winfo_width(), self.image_label.winfo_height()))

        self.tk_image = ImageTk.PhotoImage(pil_image)

        self.image_label.config(image=self.tk_image, text="")

        self.btn_analyze.config(state=tk.NORMAL)
        self.btn_draw_contour.config(state=tk.NORMAL)
        self.clear_results()

    def clear_results(self):
        """Sonuç etiketlerini temizler."""
        self.lbl_result_triangle.config(text="Üçgen Sayısı: -")
        self.lbl_result_rectangle.config(text="Dörtgen Sayısı: -")
        self.lbl_result_circle.config(text="Daire Sayısı: -")
        self.lbl_result_other.config(text="Diğer Şekiller: -")

    def analyze_image(self):
        """Resmi analiz eder ve sonuçları GUI'ye yazar (Soru 1'in mantığı)."""
        if self.cv_image is None:
            messagebox.showwarning("Uyarı", "Lütfen önce bir resim yükleyin.")
            return

        gray = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2GRAY)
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

        self.lbl_result_triangle.config(text=f"Üçgen Sayısı: {shape_counts['triangle']}")
        self.lbl_result_rectangle.config(text=f"Dörtgen Sayısı: {shape_counts['rectangle']}")
        self.lbl_result_circle.config(text=f"Daire Sayısı: {shape_counts['circle']}")
        self.lbl_result_other.config(text=f"Diğer Şekiller: {shape_counts['other']}")

        messagebox.showinfo("Analiz Tamamlandı", "Şekil sayma işlemi bitti.")

        return shape_counts

    def draw_and_save_contours(self):
        """Seçilen şeklin konturlarını çizer ve kaydeder (Soru 4'ün mantığı)."""
        if self.cv_image is None:
            messagebox.showwarning("Uyarı", "Lütfen önce bir resim yükleyin.")
            return

        shape_to_draw = self.combo_shape.get()

        gray = cv2.cvtColor(self.cv_image, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        _, thresh = cv2.threshold(blurred, 240, 255, cv2.THRESH_BINARY_INV)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        contours_to_draw = []

        for cnt in contours:
            if cv2.contourArea(cnt) < 100:
                continue

            perimeter = cv2.arcLength(cnt, True)
            approx = cv2.approxPolyDP(cnt, 0.03 * perimeter, True)
            corner_count = len(approx)

            shape_name = ""
            if corner_count == 3:
                shape_name = "triangle"
            elif corner_count == 4:
                shape_name = "rectangle"
            elif corner_count > 7:
                shape_name = "circle"

            if shape_name == shape_to_draw:
                contours_to_draw.append(cnt)

        if not contours_to_draw:
            messagebox.showinfo("Sonuç", f"'{shape_to_draw}' tipinde çizilecek bir şekil bulunamadı.")
            return

        contour_image = np.zeros_like(self.cv_image)
        cv2.drawContours(contour_image, contours_to_draw, -1, (0, 255, 0), 3)

        output_filename = f"konturlar_{shape_to_draw}_{np.random.randint(100)}.png"
        cv2.imwrite(output_filename, contour_image)

        messagebox.showinfo("Başarılı", f"Konturlar '{output_filename}' dosyasına kaydedildi.")


if __name__ == "__main__":
    root = tk.Tk()
    app = ShapeAnalyzerApp(root)
    root.mainloop()