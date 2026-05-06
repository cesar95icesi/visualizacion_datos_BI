# Proyecto: Visualización de Datos con Power BI y Tableau

**Clase práctica de visualización de datos — Especialización en Ciencia de Datos**

Este proyecto demuestra cómo conectar Power BI y Tableau a un backend propio
construido con Flask, usando datos reales del Banco Mundial.

**Dataset:** PIB per cápita (USD corrientes) · 11 países de América Latina · 2000–2022  
**Fuente:** [World Bank Open Data](https://data.worldbank.org/indicator/NY.GDP.PCAP.CD) — sin autenticación, acceso libre

---

## Estructura del proyecto

```
proyecto_visualizacion/
├── api/
│   ├── app.py              # API Flask con 4 endpoints
│   ├── data_loader.py      # Carga, caché y transformación de datos
│   ├── requirements.txt    # Dependencias Python
│   ├── data/               # Caché CSV (se crea automáticamente)
│   └── README.md           # Documentación detallada de endpoints
├── powerbi/
│   └── instrucciones.md    # Guía paso a paso para Power BI Desktop
├── tableau/
│   ├── instrucciones.md    # Guía con Método CSV y Método WDC
│   └── wdc/
│       └── connector.html  # Web Data Connector para Tableau Desktop
├── otras_herramientas.md   # Referencia para diapositivas de clase
└── README.md               # Este archivo
```

---

## Inicio rápido (menos de 5 minutos)

### Requisitos

- Python 3.10 o superior
- Power BI Desktop (descarga gratuita) o Tableau Public (descarga gratuita)
- Conexión a Internet (solo para la primera descarga de datos)

### 1. Instalar dependencias e iniciar la API

```bash
cd api
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
python app.py
```

La primera vez descarga datos del Banco Mundial (~20 segundos).  
Las ejecuciones siguientes cargan desde caché y arrancan en menos de 2 segundos.

### 2. Verificar que la API funciona

Abre en el navegador:

| URL | Descripción |
|-----|-------------|
| `http://localhost:5000` | Directorio de endpoints |
| `http://localhost:5000/api/kpis` | KPIs del año más reciente |
| `http://localhost:5000/api/serie-tiempo` | Serie temporal (JSON) |
| `http://localhost:5000/api/por-categoria` | Comparativo por país y región |
| `http://localhost:5000/api/datos-csv` | Descarga CSV completo |

### 3. Conectar tu herramienta BI

- **Power BI Desktop:** sigue `powerbi/instrucciones.md`
- **Tableau Public:** sigue `tableau/instrucciones.md` → Método A (CSV)
- **Tableau Desktop:** sigue `tableau/instrucciones.md` → Método B (WDC)

---

## Descripción de los endpoints

| Endpoint | Método | Formato | Uso recomendado |
|---|---|---|---|
| `/api/kpis` | GET | JSON | Tarjetas KPI · métricas de resumen |
| `/api/serie-tiempo` | GET | JSON | Gráfico de línea · tendencia histórica |
| `/api/por-categoria` | GET | JSON | Barras comparativas · país y región |
| `/api/datos-csv` | GET | CSV | Fuente única para todas las visualizaciones |

---

## Power BI vs Tableau — Tabla comparativa

| Criterio | Power BI | Tableau |
|---|---|---|
| **Costo** | Gratuito (Desktop) · ~$10/mes por usuario (Service) | Gratuito (Public) · ~$75/mes (Creator) |
| **Versión gratuita** | Power BI Desktop sin límite de tiempo | Tableau Public (datos publicados online) |
| **Curva de aprendizaje** | Moderada — intuitiva para usuarios de Excel | Alta al inicio — muy potente una vez dominado |
| **Conexión a APIs REST** | Conector Web nativo · Power Query M | WDC (requiere desarrollo) o CSV desde URL |
| **Transformación de datos** | Power Query Editor — muy completo, sin código | Tableau Prep (producto separado) o joins en libro |
| **Cálculos personalizados** | DAX — lenguaje potente para modelos tabulares | Campos calculados con sintaxis propia |
| **Visualizaciones nativas** | ~30 tipos + marketplace de custom visuals | ~25 tipos + extensiones de comunidad |
| **Mapas geográficos** | Integración con Bing Maps | Integración con Mapbox y OpenStreetMap |
| **Colaboración en nube** | Power BI Service — integrado con Microsoft 365 | Tableau Server / Tableau Cloud |
| **Publicación gratuita** | Limitada (requiere cuenta Microsoft) | Tableau Public — completamente gratuita |
| **Actualizaciones programadas** | Power BI Service (gateway para datos locales) | Tableau Server / Cloud |
| **Fortaleza principal** | Integración con ecosistema Microsoft y Excel | Exploración visual de datos · storytelling |
| **Limitación principal** | Menos flexible para datos no estructurados | Costo de licencia elevado para equipos grandes |
| **Ideal para un científico de datos** | Reportes corporativos · integración con Azure ML | Análisis exploratorio · presentaciones ejecutivas |

### ¿Cuándo elegir uno sobre el otro?

**Elige Power BI si:**
- Tu organización ya usa Microsoft 365 / Azure
- Necesitas integración profunda con Excel y SharePoint
- El equipo tiene perfiles mixtos (técnicos y no técnicos)
- El presupuesto es ajustado y la versión Desktop cubre las necesidades

**Elige Tableau si:**
- La prioridad es la exploración visual rápida de datos complejos
- Necesitas hacer storytelling con datos para audiencias ejecutivas
- Trabajas con datos de múltiples fuentes sin una estructura fija
- El equipo puede invertir en la curva de aprendizaje y el costo de licencia

---

## Flujo de trabajo del laboratorio

```
Banco Mundial API
       │
       ▼ (primera vez)
   data_loader.py
       │
       ├──► data/pib_latam.csv  (caché local)
       │
       ▼
    app.py  (Flask)
       │
       ├──► /api/kpis           ──► Power BI Card / Tableau Texto
       ├──► /api/serie-tiempo   ──► Power BI Línea / Tableau Línea
       ├──► /api/por-categoria  ──► Power BI Barras / Tableau Barras
       └──► /api/datos-csv      ──► Tableau Public (CSV) / WDC
```

---

## Resumen del dataset

| Variable | Descripción |
|---|---|
| `iso` | Código ISO 3166-1 alpha-3 (ARG, BRA, CHL…) |
| `pais` | Nombre del país en español |
| `region` | Subregión: Andina, Cono Sur, Brasil, México y C.A. |
| `anio` | Año (2000–2022) |
| `pib_per_capita` | PIB per cápita en USD corrientes (Banco Mundial) |

**Países incluidos:** Argentina, Bolivia, Brasil, Chile, Colombia, Ecuador,
México, Paraguay, Perú, Uruguay, Venezuela

---

## Recursos adicionales

- [Documentación Flask](https://flask.palletsprojects.com/)
- [Documentación Power BI](https://learn.microsoft.com/power-bi/)
- [Documentación Tableau](https://help.tableau.com/)
- [API del Banco Mundial](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392)
- [Tableau WDC SDK](https://tableau.github.io/webdataconnector/)
- Otras herramientas de visualización → ver `otras_herramientas.md`
