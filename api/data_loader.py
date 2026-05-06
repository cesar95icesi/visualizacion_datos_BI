"""
Módulo de carga, caché y transformación de datos.
Fuente: Banco Mundial — indicador NY.GDP.PCAP.CD (PIB per cápita, USD corrientes).

Estrategia de resiliencia (orden de prioridad):
  1. Caché local en CSV  →  evita llamadas repetidas durante la clase
  2. API del Banco Mundial  →  descarga la primera vez
  3. Datos de respaldo embebidos  →  si la API falla y no hay caché
"""

import os
import requests
import pandas as pd

# ──────────────────────────────────────────────────────────────────────────── #
#  Configuración
# ──────────────────────────────────────────────────────────────────────────── #

# (nombre, region, latitud, longitud) — coordenadas de la capital de cada país
PAISES = {
    "ARG": ("Argentina",  "Cono Sur",      -34.6037, -58.3816),
    "BOL": ("Bolivia",    "Andina",        -16.5000, -68.1500),
    "BRA": ("Brasil",     "Brasil",        -15.7942, -47.8825),
    "CHL": ("Chile",      "Cono Sur",      -33.4489, -70.6693),
    "COL": ("Colombia",   "Andina",          4.7110, -74.0721),
    "ECU": ("Ecuador",    "Andina",         -0.1807, -78.4678),
    "MEX": ("México",     "México y C.A.",  19.4326, -99.1332),
    "PER": ("Perú",       "Andina",        -12.0464, -77.0428),
    "PRY": ("Paraguay",   "Cono Sur",      -25.2637, -57.5759),
    "URY": ("Uruguay",    "Cono Sur",      -34.9011, -56.1645),
    "VEN": ("Venezuela",  "Andina",         10.4806, -66.9036),
}

WB_URL    = "https://api.worldbank.org/v2/country/{iso}/indicator/NY.GDP.PCAP.CD"
CACHE_CSV = os.path.join(os.path.dirname(__file__), "data", "pib_latam.csv")

# Valores de respaldo: datos reales de referencia para los años 2000, 2010 y 2022.
# Solo se usan si la API del Banco Mundial no responde Y no existe caché local.
DATOS_FALLBACK = [
    # ARG
    {"iso":"ARG","pais":"Argentina","region":"Cono Sur",      "anio":2000,"pib_per_capita":7681.00},
    {"iso":"ARG","pais":"Argentina","region":"Cono Sur",      "anio":2005,"pib_per_capita":5098.00},
    {"iso":"ARG","pais":"Argentina","region":"Cono Sur",      "anio":2010,"pib_per_capita":10386.00},
    {"iso":"ARG","pais":"Argentina","region":"Cono Sur",      "anio":2015,"pib_per_capita":13432.00},
    {"iso":"ARG","pais":"Argentina","region":"Cono Sur",      "anio":2020,"pib_per_capita":8433.00},
    {"iso":"ARG","pais":"Argentina","region":"Cono Sur",      "anio":2022,"pib_per_capita":13738.00},
    # BOL
    {"iso":"BOL","pais":"Bolivia",  "region":"Andina",        "anio":2000,"pib_per_capita":1019.00},
    {"iso":"BOL","pais":"Bolivia",  "region":"Andina",        "anio":2005,"pib_per_capita":1010.00},
    {"iso":"BOL","pais":"Bolivia",  "region":"Andina",        "anio":2010,"pib_per_capita":2124.00},
    {"iso":"BOL","pais":"Bolivia",  "region":"Andina",        "anio":2015,"pib_per_capita":3124.00},
    {"iso":"BOL","pais":"Bolivia",  "region":"Andina",        "anio":2020,"pib_per_capita":2881.00},
    {"iso":"BOL","pais":"Bolivia",  "region":"Andina",        "anio":2022,"pib_per_capita":3548.00},
    # BRA
    {"iso":"BRA","pais":"Brasil",   "region":"Brasil",        "anio":2000,"pib_per_capita":3750.00},
    {"iso":"BRA","pais":"Brasil",   "region":"Brasil",        "anio":2005,"pib_per_capita":4789.00},
    {"iso":"BRA","pais":"Brasil",   "region":"Brasil",        "anio":2010,"pib_per_capita":11285.00},
    {"iso":"BRA","pais":"Brasil",   "region":"Brasil",        "anio":2015,"pib_per_capita":8538.00},
    {"iso":"BRA","pais":"Brasil",   "region":"Brasil",        "anio":2020,"pib_per_capita":6797.00},
    {"iso":"BRA","pais":"Brasil",   "region":"Brasil",        "anio":2022,"pib_per_capita":8917.00},
    # CHL
    {"iso":"CHL","pais":"Chile",    "region":"Cono Sur",      "anio":2000,"pib_per_capita":5073.00},
    {"iso":"CHL","pais":"Chile",    "region":"Cono Sur",      "anio":2005,"pib_per_capita":7608.00},
    {"iso":"CHL","pais":"Chile",    "region":"Cono Sur",      "anio":2010,"pib_per_capita":12808.00},
    {"iso":"CHL","pais":"Chile",    "region":"Cono Sur",      "anio":2015,"pib_per_capita":13416.00},
    {"iso":"CHL","pais":"Chile",    "region":"Cono Sur",      "anio":2020,"pib_per_capita":12972.00},
    {"iso":"CHL","pais":"Chile",    "region":"Cono Sur",      "anio":2022,"pib_per_capita":15356.00},
    # COL
    {"iso":"COL","pais":"Colombia", "region":"Andina",        "anio":2000,"pib_per_capita":2478.00},
    {"iso":"COL","pais":"Colombia", "region":"Andina",        "anio":2005,"pib_per_capita":3393.00},
    {"iso":"COL","pais":"Colombia", "region":"Andina",        "anio":2010,"pib_per_capita":6250.00},
    {"iso":"COL","pais":"Colombia", "region":"Andina",        "anio":2015,"pib_per_capita":6057.00},
    {"iso":"COL","pais":"Colombia", "region":"Andina",        "anio":2020,"pib_per_capita":5333.00},
    {"iso":"COL","pais":"Colombia", "region":"Andina",        "anio":2022,"pib_per_capita":6663.00},
    # ECU
    {"iso":"ECU","pais":"Ecuador",  "region":"Andina",        "anio":2000,"pib_per_capita":1296.00},
    {"iso":"ECU","pais":"Ecuador",  "region":"Andina",        "anio":2005,"pib_per_capita":2741.00},
    {"iso":"ECU","pais":"Ecuador",  "region":"Andina",        "anio":2010,"pib_per_capita":4602.00},
    {"iso":"ECU","pais":"Ecuador",  "region":"Andina",        "anio":2015,"pib_per_capita":6001.00},
    {"iso":"ECU","pais":"Ecuador",  "region":"Andina",        "anio":2020,"pib_per_capita":5606.00},
    {"iso":"ECU","pais":"Ecuador",  "region":"Andina",        "anio":2022,"pib_per_capita":6205.00},
    # MEX
    {"iso":"MEX","pais":"México",   "region":"México y C.A.", "anio":2000,"pib_per_capita":6604.00},
    {"iso":"MEX","pais":"México",   "region":"México y C.A.", "anio":2005,"pib_per_capita":7878.00},
    {"iso":"MEX","pais":"México",   "region":"México y C.A.", "anio":2010,"pib_per_capita":9143.00},
    {"iso":"MEX","pais":"México",   "region":"México y C.A.", "anio":2015,"pib_per_capita":9009.00},
    {"iso":"MEX","pais":"México",   "region":"México y C.A.", "anio":2020,"pib_per_capita":8347.00},
    {"iso":"MEX","pais":"México",   "region":"México y C.A.", "anio":2022,"pib_per_capita":10046.00},
    # PER
    {"iso":"PER","pais":"Perú",     "region":"Andina",        "anio":2000,"pib_per_capita":1981.00},
    {"iso":"PER","pais":"Perú",     "region":"Andina",        "anio":2005,"pib_per_capita":2818.00},
    {"iso":"PER","pais":"Perú",     "region":"Andina",        "anio":2010,"pib_per_capita":5182.00},
    {"iso":"PER","pais":"Perú",     "region":"Andina",        "anio":2015,"pib_per_capita":6122.00},
    {"iso":"PER","pais":"Perú",     "region":"Andina",        "anio":2020,"pib_per_capita":5922.00},
    {"iso":"PER","pais":"Perú",     "region":"Andina",        "anio":2022,"pib_per_capita":6791.00},
    # PRY
    {"iso":"PRY","pais":"Paraguay", "region":"Cono Sur",      "anio":2000,"pib_per_capita":1674.00},
    {"iso":"PRY","pais":"Paraguay", "region":"Cono Sur",      "anio":2005,"pib_per_capita":1289.00},
    {"iso":"PRY","pais":"Paraguay", "region":"Cono Sur",      "anio":2010,"pib_per_capita":2960.00},
    {"iso":"PRY","pais":"Paraguay", "region":"Cono Sur",      "anio":2015,"pib_per_capita":4098.00},
    {"iso":"PRY","pais":"Paraguay", "region":"Cono Sur",      "anio":2020,"pib_per_capita":4889.00},
    {"iso":"PRY","pais":"Paraguay", "region":"Cono Sur",      "anio":2022,"pib_per_capita":5765.00},
    # URY
    {"iso":"URY","pais":"Uruguay",  "region":"Cono Sur",      "anio":2000,"pib_per_capita":7006.00},
    {"iso":"URY","pais":"Uruguay",  "region":"Cono Sur",      "anio":2005,"pib_per_capita":5347.00},
    {"iso":"URY","pais":"Uruguay",  "region":"Cono Sur",      "anio":2010,"pib_per_capita":12281.00},
    {"iso":"URY","pais":"Uruguay",  "region":"Cono Sur",      "anio":2015,"pib_per_capita":15614.00},
    {"iso":"URY","pais":"Uruguay",  "region":"Cono Sur",      "anio":2020,"pib_per_capita":15438.00},
    {"iso":"URY","pais":"Uruguay",  "region":"Cono Sur",      "anio":2022,"pib_per_capita":17311.00},
    # VEN
    {"iso":"VEN","pais":"Venezuela","region":"Andina",        "anio":2000,"pib_per_capita":4929.00},
    {"iso":"VEN","pais":"Venezuela","region":"Andina",        "anio":2005,"pib_per_capita":6426.00},
    {"iso":"VEN","pais":"Venezuela","region":"Andina",        "anio":2010,"pib_per_capita":13590.00},
    {"iso":"VEN","pais":"Venezuela","region":"Andina",        "anio":2014,"pib_per_capita":16054.00},
    {"iso":"VEN","pais":"Venezuela","region":"Andina",        "anio":2018,"pib_per_capita":3364.00},
    {"iso":"VEN","pais":"Venezuela","region":"Andina",        "anio":2021,"pib_per_capita":1570.00},
]


# ──────────────────────────────────────────────────────────────────────────── #
#  Carga de datos
# ──────────────────────────────────────────────────────────────────────────── #

def _obtener_desde_banco_mundial() -> pd.DataFrame:
    """
    Descarga datos del Banco Mundial para los 11 países configurados.
    Retorna DataFrame limpio o lanza excepción si todas las llamadas fallan.
    """
    registros = []
    for iso, (nombre, region, lat, lon) in PAISES.items():
        params = {"format": "json", "per_page": "100", "date": "2000:2022"}
        try:
            resp = requests.get(WB_URL.format(iso=iso), params=params, timeout=10)
            resp.raise_for_status()
            payload = resp.json()

            # El Banco Mundial devuelve: [metadata_dict, [lista_de_registros]]
            if len(payload) < 2 or not payload[1]:
                continue

            for item in payload[1]:
                if item.get("value") is None:
                    continue
                registros.append({
                    "iso":            iso,
                    "pais":           nombre,
                    "region":         region,
                    "latitud":        lat,
                    "longitud":       lon,
                    "anio":           int(item["date"]),
                    "pib_per_capita": round(float(item["value"]), 2),
                })
        except requests.RequestException:
            # Si un país falla, continuamos con los demás
            continue

    if not registros:
        raise RuntimeError("No se pudo obtener datos del Banco Mundial.")

    return (
        pd.DataFrame(registros)
        .sort_values(["pais", "anio"])
        .reset_index(drop=True)
    )


def _guardar_cache(df: pd.DataFrame) -> None:
    os.makedirs(os.path.dirname(CACHE_CSV), exist_ok=True)
    df.to_csv(CACHE_CSV, index=False)


def _cargar_cache() -> pd.DataFrame:
    df = pd.read_csv(CACHE_CSV)
    df["anio"]           = df["anio"].astype(int)
    df["pib_per_capita"] = df["pib_per_capita"].astype(float)
    return df


def _agregar_coordenadas(df: pd.DataFrame) -> pd.DataFrame:
    """Garantiza que el DataFrame tenga columnas latitud/longitud por país."""
    coords = pd.DataFrame(
        [{"iso": iso, "latitud": lat, "longitud": lon}
         for iso, (_, _, lat, lon) in PAISES.items()]
    )
    if "latitud" in df.columns and "longitud" in df.columns:
        return df
    df = df.merge(coords, on="iso", how="left")
    df["latitud"]  = df["latitud"].astype(float)
    df["longitud"] = df["longitud"].astype(float)
    return df


def cargar_datos() -> pd.DataFrame:
    """
    Punto de entrada principal.
    Prioridad: caché CSV → Banco Mundial → datos de respaldo embebidos.
    Si el caché es de una versión anterior sin lat/lon, se regenera.
    """
    if os.path.exists(CACHE_CSV):
        df_cache = _cargar_cache()
        if {"latitud", "longitud"}.issubset(df_cache.columns):
            print(f"[data_loader] Usando caché: {CACHE_CSV}")
            return df_cache
        print("[data_loader] Caché sin coordenadas — regenerando...")

    print("[data_loader] Descargando datos del Banco Mundial (primera vez)...")
    try:
        df = _obtener_desde_banco_mundial()
        _guardar_cache(df)
        print(f"[data_loader] {len(df)} registros guardados en {CACHE_CSV}")
        return df
    except Exception as exc:
        print(f"[data_loader] ADVERTENCIA — usando datos de respaldo. Causa: {exc}")
        df = pd.DataFrame(DATOS_FALLBACK)
        df["anio"]           = df["anio"].astype(int)
        df["pib_per_capita"] = df["pib_per_capita"].astype(float)
        return _agregar_coordenadas(df)


# ──────────────────────────────────────────────────────────────────────────── #
#  Transformaciones para cada endpoint
# ──────────────────────────────────────────────────────────────────────────── #

def calcular_kpis(df: pd.DataFrame) -> dict:
    """KPIs del año más reciente con mayor cobertura de datos."""
    anio_ref   = int(df["anio"].max())
    ultimo_año = df[df["anio"] == anio_ref].copy()

    return {
        "anio_referencia":             anio_ref,
        "total_paises":                int(ultimo_año["pais"].nunique()),
        "promedio_pib_per_capita_usd": round(float(ultimo_año["pib_per_capita"].mean()), 2),
        "max_pib_per_capita_usd":      round(float(ultimo_año["pib_per_capita"].max()), 2),
        "min_pib_per_capita_usd":      round(float(ultimo_año["pib_per_capita"].min()), 2),
        "pais_mayor_pib":              str(ultimo_año.loc[ultimo_año["pib_per_capita"].idxmax(), "pais"]),
        "pais_menor_pib":              str(ultimo_año.loc[ultimo_año["pib_per_capita"].idxmin(), "pais"]),
    }


def serie_por_anio(df: pd.DataFrame) -> list:
    """Promedio regional de PIB per cápita agrupado por año, ordenado cronológicamente."""
    serie = (
        df.groupby("anio")["pib_per_capita"]
        .mean()
        .round(2)
        .reset_index()
        .rename(columns={"pib_per_capita": "promedio_pib_per_capita"})
        .sort_values("anio")
    )
    # El año se convierte a string para compatibilidad con ejes de fecha en Power BI
    serie["anio"] = serie["anio"].astype(str)
    return serie.to_dict(orient="records")


def agrupado_por_categoria(df: pd.DataFrame) -> dict:
    """PIB por país y por región para el año más reciente disponible."""
    anio_ref   = int(df["anio"].max())
    ultimo_año = df[df["anio"] == anio_ref].copy()

    columnas_pais = ["pais", "region", "iso", "latitud", "longitud", "pib_per_capita"]
    columnas_pais = [c for c in columnas_pais if c in ultimo_año.columns]
    por_pais = (
        ultimo_año[columnas_pais]
        .sort_values("pib_per_capita", ascending=False)
        .to_dict(orient="records")
    )

    por_region = (
        ultimo_año.groupby("region")["pib_per_capita"]
        .mean()
        .round(2)
        .reset_index()
        .rename(columns={"pib_per_capita": "promedio_pib_per_capita"})
        .sort_values("promedio_pib_per_capita", ascending=False)
        .to_dict(orient="records")
    )

    return {
        "anio_referencia": anio_ref,
        "por_pais":        por_pais,
        "por_region":      por_region,
    }
