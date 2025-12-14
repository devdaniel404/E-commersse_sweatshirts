import datetime
from statistics import mean
##dorado tarde
# Datos históricos de "La Quinta"
resultados = [
    {"fecha": "2025-11-12", "numero": 957, "quinta": 9},
    {"fecha": "2025-11-11", "numero": 1678, "quinta": 9},
    {"fecha": "2025-11-10", "numero": 5622, "quinta": 9},
    {"fecha": "2025-11-08", "numero": 7462, "quinta": 8},
    {"fecha": "2025-11-07", "numero": 2089, "quinta": 1},
    {"fecha": "2025-11-06", "numero": 2154, "quinta": 6},
    {"fecha": "2025-11-05", "numero": 9377, "quinta": 8},
    {"fecha": "2025-11-04", "numero": 7425, "quinta": 2},
    {"fecha": "2025-11-03", "numero": 9764, "quinta": 0},
    {"fecha": "2025-11-01", "numero": 4287, "quinta": 5},
    {"fecha": "2025-10-31", "numero": 8339, "quinta": 7},
]

# Extraer números
numeros = [r["numero"] for r in resultados]

# Estrategia 1: Promedio de los últimos 3 números
promedio = round(mean(numeros[-3:]))

# Estrategia 2: Tendencia por diferencia promedio
diferencias = [j - i for i, j in zip(numeros[:-1], numeros[1:])]
tendencia = round(numeros[-1] + mean(diferencias[-3:]))

# Calcular próxima fecha (día siguiente al último)
ultima_fecha = datetime.datetime.strptime(resultados[0]["fecha"], "%Y-%m-%d")
siguiente_fecha = ultima_fecha + datetime.timedelta(days=1)

# Mostrar predicciones
print("📅 Próximo sorteo:", siguiente_fecha.strftime("%A %d de %B de %Y"))
print("🔮 Predicción por promedio:", promedio)
print("📈 Predicción por tendencia:", tendencia)
