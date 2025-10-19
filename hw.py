import cv2

img = cv2.imread('pika.png', 1)
B, G, R = cv2.split(img)

cv2.imshow('blue', B)
cv2.imshow('green', G)
cv2.imshow('red', R)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray = cv2.imread('pika.png', 0)
cv2.imshow('grayscale', gray)
cv2.waitKey(0)
cv2.destroyAllWindows()