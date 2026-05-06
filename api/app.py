"""
API REST — PIB per cápita en Latinoamérica
Fuente: Banco Mundial (World Bank Open Data — api.worldbank.org)
Material pedagógico para clase de visualización de datos con Power BI y Tableau.
"""

from flask import Flask, jsonify, Response
from flask_cors import CORS
import data_loader as dl

app = Flask(__name__)

# CORS habilitado globalmente: necesario para Power BI, Tableau y navegadores
CORS(app, resources={r"/*": {"origins": "*"}})

# Caché en memoria: evita re-descargar datos del Banco Mundial en cada request
_df_cache = None


def get_dataframe():
    """Retorna el dataframe cacheado; lo carga si aún no existe."""
    global _df_cache
    if _df_cache is None:
        _df_cache = dl.cargar_datos()
    return _df_cache


# ──────────────────────────────────────────────────────────────────────────── #
#  Raíz: directorio de endpoints
# ──────────────────────────────────────────────────────────────────────────── #

@app.route("/", methods=["GET"])
def raiz():
    return jsonify({
        "proyecto":    "PIB per cápita Latinoamérica — Banco Mundial",
        "descripcion": "API REST para clase de visualización de datos",
        "endpoints": {
            "GET /api/kpis":          "Indicadores clave del año más reciente",
            "GET /api/serie-tiempo":  "PIB promedio regional por año (2000-presente)",
            "GET /api/por-categoria": "PIB por país y por región (último año disponible)",
            "GET /api/datos-csv":     "Dataset completo descargable en formato CSV",
        },
        "fuente": "https://api.worldbank.org",
    }), 200


# ──────────────────────────────────────────────────────────────────────────── #
#  Endpoint 1 — KPIs
# ──────────────────────────────────────────────────────────────────────────── #

@app.route("/api/kpis", methods=["GET"])
def kpis():
    """
    Indicadores clave del año con mayor cobertura de datos.

    Respuesta (200):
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
    """
    try:
        resultado = dl.calcular_kpis(get_dataframe())
        return jsonify({"status": "ok", "data": resultado}), 200
    except Exception as exc:
        return jsonify({"status": "error", "mensaje": str(exc)}), 500


# ──────────────────────────────────────────────────────────────────────────── #
#  Endpoint 2 — Serie de tiempo
# ──────────────────────────────────────────────────────────────────────────── #

@app.route("/api/serie-tiempo", methods=["GET"])
def serie_tiempo():
    """
    PIB per cápita promedio de LATAM agregado por año (2000–presente).
    Ideal para gráficos de línea o área en Power BI / Tableau.

    Respuesta (200):
    {
        "status": "ok",
        "total": 23,
        "data": [
            {"anio": "2000", "promedio_pib_per_capita": 3821.42},
            {"anio": "2001", "promedio_pib_per_capita": 3654.80},
            ...
        ]
    }
    """
    try:
        resultado = dl.serie_por_anio(get_dataframe())
        return jsonify({"status": "ok", "total": len(resultado), "data": resultado}), 200
    except Exception as exc:
        return jsonify({"status": "error", "mensaje": str(exc)}), 500


# ──────────────────────────────────────────────────────────────────────────── #
#  Endpoint 3 — Por categoría
# ──────────────────────────────────────────────────────────────────────────── #

@app.route("/api/por-categoria", methods=["GET"])
def por_categoria():
    """
    PIB per cápita del último año, desglosado por país y por región.
    Ideal para gráficos de barras comparativos.

    Respuesta (200):
    {
        "status": "ok",
        "data": {
            "anio_referencia": 2022,
            "por_pais":   [{"pais": "Uruguay", "region": "Cono Sur", "pib_per_capita": 17311.0}, ...],
            "por_region": [{"region": "Cono Sur", "promedio_pib_per_capita": 11456.7}, ...]
        }
    }
    """
    try:
        resultado = dl.agrupado_por_categoria(get_dataframe())
        return jsonify({"status": "ok", "data": resultado}), 200
    except Exception as exc:
        return jsonify({"status": "error", "mensaje": str(exc)}), 500


# ──────────────────────────────────────────────────────────────────────────── #
#  Endpoint 4 — Dataset completo en CSV
# ──────────────────────────────────────────────────────────────────────────── #

@app.route("/api/datos-csv", methods=["GET"])
def datos_csv():
    """
    Dataset completo en formato text/csv (columnas: iso, pais, region, anio, pib_per_capita).
    Descargable directamente desde Tableau Public o cualquier herramienta BI que acepte CSV por URL.
    """
    try:
        csv_str = get_dataframe().to_csv(index=False)
        headers = {
            "Content-Disposition":    "attachment; filename=pib_latam.csv",
            "Access-Control-Allow-Origin": "*",
        }
        return Response(csv_str, mimetype="text/csv", headers=headers)
    except Exception as exc:
        return jsonify({"status": "error", "mensaje": str(exc)}), 500


# ──────────────────────────────────────────────────────────────────────────── #
#  Punto de entrada
# ──────────────────────────────────────────────────────────────────────────── #

if __name__ == "__main__":
    print("Cargando datos del Banco Mundial (puede tardar ~20 s la primera vez)...")
    get_dataframe()
    print("API lista en http://localhost:5000")
    app.run(debug=True, port=5000)
