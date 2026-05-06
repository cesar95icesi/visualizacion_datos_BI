# Integración con Power BI Desktop

**Requisito previo:** API Flask corriendo en `http://localhost:5000`  
**Software:** Power BI Desktop (descarga gratuita en microsoft.com/power-bi)

---

## 1. Conectar Power BI a la API Flask

Power BI puede consumir los endpoints JSON o el endpoint CSV. Se explican los dos
métodos; en clase se recomienda empezar con **el CSV** (más directo) y luego
mostrar el JSON como ejercicio avanzado.

---

### Método A — Endpoint CSV (recomendado para comenzar)

Este método carga el dataset completo y permite construir todas las visualizaciones
desde una sola tabla.

**Pasos:**

1. Abre **Power BI Desktop**.
2. Menú **Inicio → Obtener datos → Web**.
3. En el cuadro de diálogo escribe:
   ```
   http://localhost:5000/api/datos-csv
   ```
4. Haz clic en **Aceptar**.
5. Power BI detectará automáticamente el formato CSV y mostrará la vista previa.
6. Verifica que las columnas sean:
   `iso | pais | region | latitud | longitud | anio | pib_per_capita`
7. Si los tipos son incorrectos, en la vista previa haz clic derecho sobre el
   encabezado de columna → **Cambiar tipo** para corregirlos:
   - `anio` → Número entero
   - `pib_per_capita` → Número decimal
   - `latitud`, `longitud` → Número decimal
8. Haz clic en **Cargar** (o **Transformar datos** si quieres revisar primero).
9. **Categorización geográfica** (necesaria para los mapas): en la vista
   **Modelo** o **Datos**, selecciona la columna y en la pestaña
   **Herramientas de columna → Categoría de datos**, asigna:
   - `pais` → **País o región**
   - `latitud` → **Latitud**
   - `longitud` → **Longitud**

> **Nombre de la consulta:** en el panel derecho, renómbrala a `pib_latam`
> para que sea fácil de identificar.

---

### Método B — Endpoint JSON (para mostrar la transformación en Power Query)

Útil para enseñar cómo Power BI procesa respuestas REST anidadas.

**Pasos para `/api/serie-tiempo`:**

1. **Inicio → Obtener datos → Web** →  
   `http://localhost:5000/api/serie-tiempo`
2. Power BI muestra un **Record** raíz. Haz clic en **Transformar datos**.
3. En el **Editor de Power Query**:
   a. Haz clic en el enlace de la columna `data` (tipo *List*).
   b. En la barra de menú: **Transformar → En tabla** → Aceptar.
   c. Aparece la columna `Column1` con tipo *Record*. Haz clic en el ícono de
      expansión (⊞) en el encabezado → selecciona `anio` y `promedio_pib_per_capita`.
   d. Cambia tipos: `anio` → Texto, `promedio_pib_per_capita` → Decimal.
4. Renombra la consulta a `serie_tiempo`.
5. **Inicio → Cerrar y aplicar**.

Repite el mismo proceso para `/api/por-categoria` (la estructura anidada será
`data → por_pais` y `data → por_region` como listas separadas).

---

## 2. Crear las visualizaciones

Una vez cargada la tabla `pib_latam` (Método A), construye el reporte completo.

---

### Visualización 1 — Tendencia temporal (gráfico de línea)

**Objetivo:** mostrar cómo evolucionó el PIB per cápita promedio de LATAM
entre 2000 y 2022.

**Pasos:**

1. En el panel **Visualizaciones**, selecciona **Gráfico de líneas**.
2. Arrastra los campos:
   - **Eje X:** `anio` (colócalo como categoría, no jerarquía de fecha)
   - **Valores Y:** `pib_per_capita` → cambia la agregación a **Promedio**
3. En el panel **Filtros** de la visual, agrega `anio` y filtra del año 2000 en
   adelante para excluir posibles datos nulos.
4. **Formato:**
   - Activa etiquetas de datos para los años 2000, 2010 y 2022.
   - Título: "Evolución del PIB per cápita promedio — LATAM (2000–2022)".
   - Color de línea: azul oscuro (#1F4E79).

> **Nota pedagógica:** señala la caída de 2001–2002 (crisis Argentina) y la de
> 2015–2016 (caída del precio del petróleo). El gráfico hace visible lo que los
> números solos no comunican.

---

### Visualización 2 — Comparativo por categoría (barras horizontales)

**Objetivo:** comparar el PIB per cápita de cada país en el año más reciente.

**Pasos:**

1. Selecciona **Gráfico de barras agrupadas** (horizontal).
2. Arrastra:
   - **Eje Y:** `pais`
   - **Valores X:** `pib_per_capita` → agregación **Promedio** (o **Último** si
     quieres solo el año más reciente)
   - **Leyenda:** `region` (opcional — colorea por región)
3. Filtra por el año más reciente: en el panel **Filtros de visual**, agrega
   `anio` y selecciona **2022** (o el máximo disponible).
4. Ordena las barras de mayor a menor: haz clic en los tres puntos (···) de la
   visual → **Ordenar por → pib_per_capita → Descendente**.
5. **Formato:**
   - Activa etiquetas de datos y formatea como moneda: `$#,0 USD`.
   - Título: "PIB per cápita por país — 2022 (USD corrientes)".

---

### Visualización 3 — Tarjeta de KPI (Card)

**Objetivo:** resaltar la métrica principal en un único número grande.

**Pasos:**

1. Selecciona la visual **Tarjeta (Card)**.
2. Arrastra `pib_per_capita` al campo **Campos** → cambia la agregación a
   **Promedio**.
3. Filtra la visual por `anio = 2022`.
4. **Formato:**
   - Etiqueta de la tarjeta: "PIB per cápita promedio LATAM 2022".
   - Formato del valor: moneda con símbolo `$` y sin decimales.
   - Color de fondo de la tarjeta: azul claro (#D6E4F7).

**Variante:** crea tres tarjetas adicionales con `pais_mayor_pib`, `pais_menor_pib`
y `total_paises` conectadas al endpoint `/api/kpis` (Método B de JSON).

---

### Visualización 4 — Mapa de burbujas (geográfico)

**Objetivo:** ubicar cada país en el mapa y representar su PIB per cápita
con el tamaño de la burbuja.

**Pasos:**

1. En el panel **Visualizaciones**, selecciona **Mapa** (ícono del globo).
2. Arrastra los campos:
   - **Latitud:** `latitud`  → agregación **No resumir** (clic en la flecha de la píldora → *No resumir*).
   - **Longitud:** `longitud` → agregación **No resumir**.
   - **Tamaño de burbuja:** `pib_per_capita` → agregación **Promedio**.
   - **Información sobre herramientas:** `pais` y `pib_per_capita`.
   - **Leyenda (opcional):** `region` para colorear por región.
3. Filtra por el año más reciente: panel **Filtros de visual** → `anio` = **2022**.
4. **Formato:**
   - Estilo del mapa: *Carretera* o *Escala de grises*.
   - Tamaño de burbuja: ajusta el rango entre 10 y 60.
   - Título: "PIB per cápita por país — Mapa LATAM 2022".

> **Nota pedagógica:** sin la categorización geográfica del paso 9, Power BI
> intenta interpretar la latitud/longitud como medidas y las suma — lo que
> produce un único punto en mitad del Atlántico. Si ves ese síntoma, vuelve a
> revisar **Herramientas de columna → Categoría de datos**.

---

## 3. Componer el reporte

Distribuye las tres visualizaciones en una sola página siguiendo este diseño
sugerido:

```
┌──────────────────────────────────────────────────────────┐
│  TÍTULO DEL REPORTE                                       │
├─────────────┬─────────────┬──────────────────────────────┤
│  Card KPI   │  Card KPI   │  Gráfico de línea             │
│  Promedio   │  País líder │  Tendencia 2000–2022          │
├─────────────┴─────────────┼──────────────────────────────┤
│  Mapa de burbujas LATAM   │  Barras horizontales           │
│  (latitud / longitud)     │  Comparativo por país          │
└───────────────────────────┴──────────────────────────────┘
```

---

## 4. Actualizar manualmente el origen de datos

Power BI Desktop no actualiza datos en tiempo real; hay que hacerlo manualmente:

1. Asegúrate de que la API Flask esté corriendo.
2. Menú **Inicio → Actualizar**.

Para que la actualización funcione en un futuro servicio publicado en la nube,
la API necesitaría estar en una URL pública (no localhost). Esto es material
para una clase más avanzada de despliegue.

---

## 5. Buenas prácticas de diseño de reportes en Power BI

| Práctica | Por qué importa |
|---|---|
| Usa paletas de colores coherentes | Reduce la carga cognitiva del lector |
| Limita a 3–5 visualizaciones por página | Evita el "efecto dashboard de navidad" |
| Siempre incluye fuente y fecha de actualización | Genera confianza en los datos |
| Usa filtros de segmentación (slicers) para el año | Permite exploración sin abrir Power Query |
| Nombra las consultas de forma descriptiva | Facilita el mantenimiento a largo plazo |
| Evita gráficos de torta para más de 4 categorías | Las barras son más precisas perceptualmente |
| Agrega texto alternativo a cada visual | Accesibilidad y documentación automática |

---

## 6. Guardar el reporte

Guarda el archivo como `powerbi/reporte_pib_latam.pbix`.  
Este archivo contiene tanto el modelo de datos como las visualizaciones y puede
compartirse sin necesidad de acceso a la API Flask.
