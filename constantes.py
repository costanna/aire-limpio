RUTA_BD = "datos/aire.db"
RUTA_HTML = "public/index.html"
DIAS_EN_LA_PAGINA = 7
NOMBRES = {
    "1": "SO2",
    "6": "CO",
    "7": "NO",
    "8": "NO2",
    "9": "PM2.5",
    "10": "PM10",
    "11": "PM1",
    "12": "NOx",
    "14": "O3",
    "22": "Black Carbon",
    "101": "SO2*",
    "106": "CO*",
    "107": "NO*",
    "108": "NO2*",
    "109": "PM2.5*",
    "110": "PM10*",
    "112": "NOx*",
    "114": "O3*",
    "999": "Black Carbon (BB)",
}
# Del conjunto "qualitat-aire-estacions-bcn" de Open Data BCN
NOMBRES_ESTACIONES = {
    "004": "Poblenou",
    "042": "Sants",
    "043": "Eixample",
    "044": "Gràcia",
    "050": "Ciutadella",
    "054": "Vall Hebron",
    "057": "Palau Reial",
    "058": "Observatori Fabra",
    "060": "Navas",
}
UNIDADES = {"6": "mg/m³", "22": "ng/m³", "106": "mg/m³", "999": "%"}
# Límites diarios de la Directiva (UE) 2024/2881, obligatorios en 2030
LIMITES_DIARIOS = {"8": 50, "10": 45, "9": 25, "1": 50, "6": 4}
MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]
MINIMO_HORAS = 18
CODIGO_NO2 = "8"
LIMITE_NO2 = 200
# Medidas internas de los aparatos, no son contaminantes
CODIGOS_INTERNOS = ["901", "995", "996", "997", "998"]
