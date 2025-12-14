import datetime
from statistics import mean

###loteria de manizales probabilidad
# Datos históricos
resultados = [
    {"fecha": "2025-11-12", "numero": 3917, "serie": "137"},
    {"fecha": "2025-11-05", "numero": 1909, "serie": "035"},
    {"fecha": "2025-10-29", "numero": 5182, "serie": "049"},
    {"fecha": "2025-10-22", "numero": 1463, "serie": "006"},
    {"fecha": "2025-10-15", "numero": 1727, "serie": "232"},
    {"fecha": "2025-10-08", "numero": 766,  "serie": "093"},
    {"fecha": "2025-10-01", "numero": 1199, "serie": "058"},
    {"fecha": "2025-09-24", "numero": 8179, "serie": "144"},
    {"fecha": "2025-09-17", "numero": 8778, "serie": "324"},
    {"fecha": "2025-09-10", "numero": 1851, "serie": "139"},
    {"fecha": "2025-08-27", "numero": 2747, "serie": "104"},
]

# Extraer solo los números
numeros = [r["numero"] for r in resultados]

# Estrategia 1: Promedio de los últimos 3 números
promedio = round(mean(numeros[-3:]))

# Estrategia 2: Diferencia promedio entre sorteos
diferencias = [j - i for i, j in zip(numeros[:-1], numeros[1:])]
tendencia = round(numeros[-1] + mean(diferencias[-3:]))

# Predecir siguiente miércoles
ultima_fecha = datetime.datetime.strptime(resultados[0]["fecha"], "%Y-%m-%d")
siguiente_miercoles = ultima_fecha + datetime.timedelta(days=7)

# Mostrar predicciones
print("📅 Siguiente sorteo:", siguiente_miercoles.strftime("%A %d de %B de %Y"))
print("🔮 Predicción por promedio:", promedio)
print("📈 Predicción por tendencia:", tendencia)
