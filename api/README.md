# API REST — PIB per cápita Latinoamérica

**Fuente de datos:** Banco Mundial — indicador `NY.GDP.PCAP.CD`  
**Cobertura:** 11 países de América Latina · años 2000–2022  
**Tecnología:** Python 3.11+ · Flask · pandas · flask-cors

---

## Instalación y arranque

```bash
# 1. Crear entorno virtual
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Levantar el servidor
flask --app app run --port 5000

# Alternativa (muestra logs de carga de datos)
python app.py
```

> **Primera ejecución:** la API descarga automáticamente los datos del Banco Mundial
> y los guarda en `data/pib_latam.csv`. Las ejecuciones siguientes usan ese caché
> y arrancan en menos de 2 segundos.
>
> Para forzar una actualización, elimina el archivo `data/pib_latam.csv` antes de
> levantar el servidor.

---

## Endpoints

### `GET /api/kpis`

Indicadores clave del año más reciente con datos disponibles.

**URL:** `http://localhost:5000/api/kpis`

**Respuesta de ejemplo:**

```json
{
  "status": "ok",
  "data": {
    "anio_referencia": 2022,
    "total_paises": 11,
    "promedio_pib_per_capita_usd": 9234.12,
    "max_pib_per_capita_usd": 17311.0,
    "min_pib_per_capita_usd": 3548.0,
    "pais_mayor_pib": "Uruguay",
    "pais_menor_pib": "Bolivia"
  }
}
```

**Uso en Power BI:** conéctalo a una visual de tipo *Tarjeta (Card)*  
**Uso en Tableau:** arrastra campos del JSON a hojas de *Texto*

---

### `GET /api/serie-tiempo`

Promedio de PIB per cápita regional agrupado por año. Incluye todos los años
con al menos un país con dato disponible.

**URL:** `http://localhost:5000/api/serie-tiempo`

**Parámetros opcionales:** ninguno (serie completa)

**Respuesta de ejemplo:**

```json
{
  "status": "ok",
  "total": 23,
  "data": [
    { "anio": "2000", "promedio_pib_per_capita": 3821.42 },
    { "anio": "2001", "promedio_pib_per_capita": 3695.80 },
    { "anio": "2022", "promedio_pib_per_capita": 9234.12 }
  ]
}
```

**Uso en Power BI:** gráfico de línea — eje X: `anio`, valores: `promedio_pib_per_capita`  
**Uso en Tableau:** dimensión: `Año`, medida: `Promedio PIB per cápita`

---

### `GET /api/por-categoria`

PIB per cápita del último año disponible, desglosado por país y por región geográfica.

**URL:** `http://localhost:5000/api/por-categoria`

**Respuesta de ejemplo:**

```json
{
  "status": "ok",
  "data": {
    "anio_referencia": 2022,
    "por_pais": [
      { "pais": "Uruguay",   "region": "Cono Sur", "iso": "URY", "pib_per_capita": 17311.0 },
      { "pais": "Chile",     "region": "Cono Sur", "iso": "CHL", "pib_per_capita": 15356.0 },
      { "pais": "Argentina", "region": "Cono Sur", "iso": "ARG", "pib_per_capita": 13738.0 }
    ],
    "por_region": [
      { "region": "Cono Sur",      "promedio_pib_per_capita": 11456.7 },
      { "region": "México y C.A.", "promedio_pib_per_capita": 10046.0 },
      { "region": "Andina",        "promedio_pib_per_capita":  5296.3 }
    ]
  }
}
```

**Uso en Power BI:** gráfico de barras — eje: `pais`, valores: `pib_per_capita`  
**Uso en Tableau:** gráfico de barras horizontales ordenado descendente

---

### `GET /api/datos-csv`

Dataset completo en formato `text/csv`. Incluye todos los países y todos los años.

**URL:** `http://localhost:5000/api/datos-csv`

**Cabeceras de respuesta:**

```
Content-Type: text/csv
Content-Disposition: attachment; filename=pib_latam.csv
```

**Columnas:**

| Columna         | Tipo    | Descripción                          |
|-----------------|---------|--------------------------------------|
| `iso`           | string  | Código ISO 3166-1 alpha-3 del país   |
| `pais`          | string  | Nombre del país en español           |
| `region`        | string  | Región geográfica dentro de LATAM    |
| `anio`          | integer | Año del dato (2000–2022)             |
| `pib_per_capita`| float   | PIB per cápita en USD corrientes     |

**Uso en Tableau Public:** descarga directa desde esta URL como fuente CSV  
**Uso en Tableau Desktop WDC:** el conector `tableau/wdc/connector.html` lee este endpoint

---

## Códigos de estado HTTP

| Código | Significado                               |
|--------|-------------------------------------------|
| `200`  | Respuesta exitosa con datos               |
| `500`  | Error interno (ver campo `mensaje`)       |

---

## Notas para el docente

- La primera llamada descarga ~11 requests al Banco Mundial. Con conexión normal
  tarda entre 10 y 30 segundos. Las llamadas siguientes son instantáneas.
- Para resetear la caché: eliminar `data/pib_latam.csv` y reiniciar Flask.
- Venezuela tiene datos hasta 2021 por limitaciones del reporte al Banco Mundial;
  los demás países llegan hasta 2022. Esto es un buen punto para discutir calidad
  de datos con los estudiantes.
