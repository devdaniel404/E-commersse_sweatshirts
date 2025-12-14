import cv2

img = cv2.imread('H:\Grubil interback\Ecomerse1\Open_cv\colores.png', 1)

img_azul, img_verde, img_rojo = cv2.split(img)

cv2.imshow('Imagen Original', img) 
cv2.imshow('Canal Azul', img_azul)
cv2.imshow('Canal Verde', img_verde)
cv2.imshow('Canal Rojo', img_rojo)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite('H:\Grubil interback\Ecomerse1\Open_cv\colores_azul.png', img_azul)
cv2.imwrite('H:\Grubil interback\Ecomerse1\Open_cv\colores_verde.png', img_verde)
cv2.imwrite('H:\Grubil interback\Ecomerse1\Open_cv\colores_rojo.png', img_rojo)
img_nueva = cv2.merge((img_rojo, img_verde, img_azul))
cv2.imshow('Imagen Nueva', img_nueva)   
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite('H:\Grubil interback\Ecomerse1\Open_cv\colores_nueva.png', img_nueva)
cv2.imwrite('H:\Grubil interback\Ecomerse1\Open_cv\colores_nueva.png', img_nueva)
merge(imagen azul, imagen verde, imagen roja)