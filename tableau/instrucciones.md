# Integración con Tableau

**Requisito previo:** API Flask corriendo en `http://localhost:5000`

Tableau ofrece dos métodos de conexión a la API Flask, según la versión disponible:

| Método | Herramienta compatible | Nivel de dificultad |
|--------|------------------------|---------------------|
| **A — CSV desde URL** | Tableau Public (gratis) y Tableau Desktop | Básico |
| **B — Web Data Connector (WDC)** | Tableau Desktop con licencia | Intermedio |

Se recomienda empezar con el Método A y presentar el WDC como demostración avanzada.

---

## Método A — Descarga del CSV (Tableau Public y Desktop)

Este método descarga el archivo CSV directamente desde la API y lo usa como
fuente de datos estática. Es el más accesible para estudiantes con Tableau Public.

### Paso 1 — Obtener el CSV

1. Con la API Flask corriendo, abre tu navegador y visita:
   ```
   http://localhost:5000/api/datos-csv
   ```
2. El navegador descargará automáticamente el archivo `pib_latam.csv`.
3. Guarda el archivo en la carpeta `proyecto_visualizacion/tableau/`.

### Paso 2 — Conectar Tableau al CSV

1. Abre **Tableau Public** (o Tableau Desktop).
2. En la pantalla de inicio, en el panel **Conectar**, haz clic en **Archivo de texto**.
3. Navega hasta `pib_latam.csv` y haz clic en **Abrir**.
4. Tableau muestra la vista previa de la tabla. Verifica los tipos de campo:
   - `iso`, `pais`, `region` → **Abc** (cadena de texto)
   - `anio` → **#** (número), o conviértelo a **fecha** si prefieres el eje temporal nativo
   - `pib_per_capita` → **#** (número decimal)
5. Si `anio` aparece como cadena, haz clic derecho en el encabezado →
   **Cambiar tipo de dato → Número (entero)**.
6. Haz clic en **Hoja 1** en la parte inferior para ir al área de trabajo.

> **Nota sobre actualizaciones:** con Tableau Public, los datos son estáticos
> (los del momento de la descarga). Para actualizar, repite los pasos 1 y 2.

---

## Método B — Web Data Connector / WDC (Tableau Desktop)

El WDC conecta Tableau directamente al endpoint JSON de la API Flask en tiempo real.
Requiere Tableau Desktop con licencia (no funciona en Tableau Public).

### Paso 1 — Servir el conector localmente

El archivo `wdc/connector.html` debe ejecutarse desde un servidor web, no como
un archivo local (`file://`). Tienes dos opciones sencillas:

**Opción rápida con Python:**
```bash
# Desde la carpeta proyecto_visualizacion/tableau/wdc/
python -m http.server 8080
```
El conector estará disponible en: `http://localhost:8080/connector.html`

**Opción con la extensión Live Server de VS Code:**
Haz clic derecho en `connector.html` → **Open with Live Server**.
Por defecto arranca en `http://127.0.0.1:5500/connector.html`.

### Paso 2 — Conectar desde Tableau Desktop

1. Abre **Tableau Desktop**.
2. En **Conectar → A un servidor**, selecciona **Web Data Connector**.
3. En el cuadro de URL, ingresa la dirección del conector:
   ```
   http://localhost:8080/connector.html
   ```
4. El formulario del WDC se cargará dentro de Tableau.
5. Verifica que la **URL base de la API** sea `http://localhost:5000`.
6. Haz clic en el botón **Conectar a Tableau**.
7. Tableau descargará el esquema y los datos. Aparecerá la tabla `pib_latam`.
8. Haz clic en **Hoja 1** para comenzar a construir visualizaciones.

> Si Tableau muestra un error de conexión, asegúrate de que:
> - La API Flask está corriendo en el puerto 5000.
> - El servidor del WDC está corriendo en el puerto 8080 (o el que hayas elegido).
> - No hay firewall bloqueando las conexiones locales.

---

## Visualización 1 — Tendencia temporal (gráfico de línea)

**Objetivo:** mostrar la evolución del PIB per cápita promedio de LATAM por año.

**Pasos:**

1. En el panel **Dimensiones**, arrastra `Anio` al estante **Columnas**.
   - Si `Anio` aparece como dimensión de fecha, haz clic derecho → **Año** exacto
     (no jerarquía). Esto muestra 2000, 2001, 2002... en vez de trimestres.
   - Si es número entero, conviértelo a dimensión discreta (clic derecho → *Convertir a discreto*).
2. Arrastra `Pib Per Capita` al estante **Filas**.
   - Tableau aplicará **SUM** por defecto. Haz clic en la píldora → cambia a **Average (AVG)**.
3. En la tarjeta **Marcas**, cambia el tipo a **Línea**.
4. Haz clic derecho en el eje Y → **Formatear** → prefijo `$`, separador de miles.
5. Título: doble clic en el título → "Evolución del PIB per cápita promedio LATAM".

**Comparativa con Power BI:**  
En Power BI el tipo de visual se selecciona antes de arrastrar campos. En Tableau
se arrastra primero y se cambia el tipo de marca después. Tableau da más control
sobre cada eje de forma inmediata (clic derecho directo); Power BI centraliza las
opciones en el panel de formato.

---

## Visualización 2 — Comparativo por categoría (barras)

**Objetivo:** comparar el PIB per cápita de cada país en el año más reciente.

**Pasos:**

1. Crea una **nueva hoja**.
2. Arrastra `Pais` al estante **Filas**.
3. Arrastra `Pib Per Capita` al estante **Columnas** → cambia a **AVG**.
4. Arrastra `Anio` al panel de **Filtros** → selecciona solo **2022**.
5. Para ordenar de mayor a menor: haz clic en el eje X → ícono de ordenación
   descendente (↓) en la barra de herramientas.
6. (Opcional) Arrastra `Region` a la tarjeta **Color** en **Marcas** para colorear
   por región geográfica.
7. Etiquetas: en la tarjeta **Marcas** → haz clic en **Etiqueta** → activa
   "Mostrar marcas de etiqueta".

**Comparativa con Power BI:**  
En Power BI los filtros se aplican en el panel lateral y afectan solo la visual
o toda la página. En Tableau cada hoja tiene sus propios filtros independientes,
lo que requiere más pasos si quieres un filtro global, pero da mayor flexibilidad
por hoja. El color por dimensión es más inmediato en Tableau (arrastrar y soltar).

---

## Visualización 3 — KPI / Métrica clave (texto grande)

**Objetivo:** mostrar el PIB per cápita promedio del año más reciente en un número
grande y visible.

**Pasos:**

1. Crea una **nueva hoja**.
2. Arrastra `Pib Per Capita` al estante **Filas** → cambia a **AVG**.
3. Arrastra `Anio` a **Filtros** → selecciona **2022**.
4. En la tarjeta **Marcas**, cambia el tipo a **Texto**.
5. Arrastra la medida `AVG(Pib Per Capita)` a la tarjeta **Marcas → Texto**.
6. Haz clic en **Texto** → formatea como `$#,###`.
7. Aumenta el tamaño de la fuente a 48pt o superior.
8. Título de la hoja: "PIB per cápita promedio LATAM — 2022".

**Comparativa con Power BI:**  
La visual *Card* de Power BI está diseñada específicamente para KPIs y se configura
en segundos. En Tableau no existe una visual "tarjeta" nativa; se simula usando
marcas de texto, lo que da más libertad de formato pero requiere más pasos.
Para métricas simples, Power BI es más intuitivo; para métricas personalizadas
con texto dinámico, Tableau ofrece más control.

---

## Crear un Dashboard en Tableau

1. Haz clic en el ícono **Nuevo panel** (parte inferior, ícono de cuadrícula).
2. Desde el panel **Hojas**, arrastra las tres hojas al área del dashboard.
3. Ajusta el tamaño: en **Tamaño del panel** → selecciona **Automático** o
   define dimensiones fijas (ej. 1200 × 800 px).
4. Agrega un título al dashboard: **Panel → Mostrar título del panel**.
5. (Opcional) Convierte una visual en filtro global: haz clic en la visual →
   ícono de embudo (▽) → **Usar como filtro**.

---

## Publicar en Tableau Public (gratis)

1. Asegúrate de tener una cuenta en **public.tableau.com** (registro gratuito).
2. Menú **Servidor → Publicar en Tableau Public**.
3. Inicia sesión con tu cuenta.
4. Asigna un nombre al workbook: `PIB Latinoamérica - Banco Mundial`.
5. Haz clic en **Publicar**.
6. Tableau abrirá el navegador con la URL pública del workbook.

> **Nota importante:** Tableau Public guarda los datos **embebidos** en el
> workbook publicado. No mantiene conexión viva con la API Flask (que es local).
> Para actualizar los datos en Tableau Public, debes re-publicar el workbook
> con un CSV actualizado.

---

## Resumen comparativo de pasos por visualización

| Visualización | Power BI | Tableau |
|---|---|---|
| Línea temporal | Arrastrar a eje X/Y, seleccionar visual, formatear | Arrastrar a Columnas/Filas, cambiar tipo de marca, formatear |
| Barras por categoría | Eje + Valores + Leyenda en panel lateral, filtrar | Filas + Columnas, filtro de hoja, ordenar en eje |
| KPI / tarjeta | Visual *Card* nativa, 2 clics | Marcas tipo Texto, ajustar fuente manualmente |
| Filtro global | Segmentador de datos en el lienzo | Filtro de dashboard → "Aplicar a hojas" |
| Publicar | Power BI Service (requiere cuenta Microsoft) | Tableau Public (cuenta gratuita) |
