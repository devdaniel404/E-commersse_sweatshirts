import os
import glob

def renombrar_imagenes(carpeta):
    # Obtiene todas las imágenes con extensiones comunes
    extensiones = ('*.jpg', '*.jpeg', '*.png', '*.bmp', '*.gif')
    imagenes = []
    for ext in extensiones:
        imagenes.extend(glob.glob(os.path.join(carpeta, ext)))
    
    # Renombra las imágenes secuencialmente
    for i, ruta_imagen in enumerate(imagenes, start=1):
        # Obtiene la extensión original del archivo
        extension = os.path.splitext(ruta_imagen)[1]
        nuevo_nombre = f"imagen{i}{extension}"
        nueva_ruta = os.path.join(carpeta, nuevo_nombre)
        
        # Renombra el archivo
        os.rename(ruta_imagen, nueva_ruta)
        print(f"Renombrado: {ruta_imagen} -> {nueva_ruta}")

# Ruta de la carpeta con las imágenes
carpeta = "H:/Grubil interback/Ecomerse1/Sweatshirts/Nuevos_diseños"
renombrar_imagenes(carpeta)
