import cv2
import numpy
import tkinter

img=cv2.imread("resim1.png",cv2.IMREAD_GRAYSCALE)
cv2.namedWindow("img",cv2.WINDOW_NORMAL)

cv2.imshow("img",img)

cv2.imwrite("copy.png",img)

cv2.waitKey(0)
cv2.destroyAllWindows()