import os
import re
import shutil
import pandas as pd
from datetime import datetime
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()

# Parámetros de conexión desde .env
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")

# Crear motor SQLAlchemy
engine = create_engine(f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# Rutas
INPUT_DIR = "H:\Grubil interback\Ecomerse1\Archivos"
PROCESSED_DIR = os.path.join(INPUT_DIR, "Procesados")
os.makedirs(PROCESSED_DIR, exist_ok=True)

# Extraer fecha del nombre del archivo
def extraer_fecha(nombre_archivo):
    match = re.search(r'CUST(\d{7})\.dat$', nombre_archivo)
    return match.group(1) if match else None

# Procesar archivos
def procesar_archivos():
    archivos = [
        f for f in os.listdir(INPUT_DIR)
        if os.path.isfile(os.path.join(INPUT_DIR, f)) and re.match(r'^COLCOLALL_CUST\d{7}\.dat$', f)
    ]

    for archivo in archivos:
        ruta_archivo = os.path.join(INPUT_DIR, archivo)
        fecha = extraer_fecha(archivo)
        print(f"📄 Procesando: {archivo} | Fecha: {fecha}")

        try:
            df = pd.read_csv(ruta_archivo, sep='|', encoding='utf-8', lineterminator='\n')
            df['fecha_archivo'] = fecha
            df.to_sql('one_fcc', engine, schema='historico_one_fcc', if_exists='append', index=False)

            # Mover archivo a carpeta Procesados
            destino = os.path.join(PROCESSED_DIR, archivo)
            shutil.move(ruta_archivo, destino)
            print(f"✅ Archivo cargado y movido a: {destino}")

        except Exception as e:
            print(f"❌ Error procesando {archivo}: {e}")

    print("🎉 Todos los archivos han sido procesados.")

if __name__ == "__main__":
    procesar_archivos()
