# Otras herramientas de visualización para mencionar en clase

> Material de referencia para la sección comparativa de la clase.  
> Cada herramienta incluye: descripción, perfil de usuario ideal,
> modelo open source / comercial, y cuándo elegirla sobre Power BI o Tableau.

---

## 1. Streamlit

**Descripción breve:**  
Framework Python que convierte scripts de análisis en aplicaciones web
interactivas con pocas líneas de código. El desarrollador escribe Python puro
(pandas, plotly, matplotlib) y Streamlit renderiza la interfaz de forma automática.

**Perfil de usuario ideal:**  
Científico de datos o analista que ya escribe Python y quiere compartir
resultados rápidamente sin aprender HTML, CSS ni JavaScript. Ideal para
prototipos internos, dashboards de exploración y demostraciones de modelos de ML.

**Modelo:** open source (Apache 2.0) · versión cloud gestionada disponible en streamlit.io

**¿Cuándo elegirlo sobre Power BI o Tableau?**  
Cuando el flujo de trabajo ya vive en Python (notebooks, pipelines de datos,
modelos de ML) y el objetivo es exponer esos resultados sin duplicarlos en
otra herramienta. Streamlit elimina la fricción de exportar datos a un sistema
externo: el mismo script que analiza también visualiza. Desventaja: no es
adecuado para usuarios no técnicos ni para reportes corporativos con control
de acceso avanzado.

---

## 2. Plotly Dash

**Descripción breve:**  
Framework Python para construir dashboards analíticos completamente personalizados
usando componentes React bajo el capó, pero programados en Python. Permite
crear interactividad compleja (callbacks, filtros encadenados, gráficos enlazados)
con control total sobre el diseño y la lógica.

**Perfil de usuario ideal:**  
Ingenieros de datos o científicos de datos con conocimientos intermedios de Python
que necesitan dashboards muy específicos que Power BI o Tableau no pueden construir
con sus conectores estándar: visualizaciones personalizadas, integración con APIs
propias, lógica condicional compleja.

**Modelo:** open source (MIT para Dash core) · Dash Enterprise para despliegue
corporativo es comercial (Plotly)

**¿Cuándo elegirlo sobre Power BI o Tableau?**  
Cuando se necesita lógica de negocio embebida en el dashboard (no solo visualización),
cuando las visualizaciones requeridas son muy específicas del dominio (mapas
personalizados, gráficos científicos, simulaciones), o cuando el stack completo
es Python y se quiere evitar herramientas externas. Requiere más tiempo de desarrollo
que Power BI para casos estándar, pero ofrece control ilimitado para casos avanzados.

---

## 3. Apache Superset

**Descripción breve:**  
Plataforma de Business Intelligence de código abierto, auto-hospedada, con interfaz
web completa. Permite conectarse directamente a bases de datos SQL (PostgreSQL, MySQL,
BigQuery, Redshift, Snowflake), construir gráficos interactivos con un editor visual
y compartir dashboards entre equipos con control de roles y permisos.

**Perfil de usuario ideal:**  
Equipos de datos que quieren una alternativa open source a Tableau Server o Power BI
Service. El administrador instala Superset en un servidor propio (Docker o Kubernetes),
y el resto del equipo usa la interfaz web sin instalar nada localmente.

**Modelo:** open source (Apache 2.0) · sin licencia comercial propia, aunque
proveedores como Preset.io ofrecen versión gestionada.

**¿Cuándo elegirlo sobre Power BI o Tableau?**  
Cuando la organización tiene restricciones de presupuesto para licencias, cuando
los datos ya viven en una base de datos SQL propia, o cuando se requiere soberanía
de datos (no enviar información a servidores de Microsoft o Salesforce). La curva
de instalación inicial es más alta que Power BI, pero el costo a largo plazo es
significativamente menor para equipos grandes.

---

## 4. Metabase

**Descripción breve:**  
Herramienta de BI diseñada para la accesibilidad: cualquier persona del equipo
(no solo analistas) puede hacer preguntas a los datos usando lenguaje natural
o un editor visual sin SQL. Se instala en minutos con Docker y se conecta a las
mismas fuentes de datos que Superset.

**Perfil de usuario ideal:**  
Equipos mixtos donde la mayoría de usuarios no son técnicos (ventas, marketing,
operaciones) pero necesitan acceso autónomo a métricas del negocio sin depender
del equipo de datos para cada consulta.

**Modelo:** open source (AGPL-3.0 para la versión Community) · Metabase Cloud y
Metabase Enterprise son comerciales con soporte y funciones avanzadas.

**¿Cuándo elegirlo sobre Power BI o Tableau?**  
Cuando la prioridad es democratizar el acceso a los datos para usuarios no técnicos
con la menor fricción posible. Metabase tiene una de las experiencias de onboarding
más rápidas del mercado: un equipo puede tener dashboards funcionando en menos de
una hora. Power BI requiere más formación inicial; Tableau más aún. Desventaja:
Metabase es menos potente para análisis avanzados o visualizaciones complejas.

---

## 5. Grafana

**Descripción breve:**  
Plataforma de visualización y monitoreo orientada a series de tiempo, métricas de
infraestructura y logs. Se integra nativamente con Prometheus, InfluxDB, Elasticsearch,
Loki y también con bases de datos SQL. Es el estándar de facto en equipos de
ingeniería para monitorear sistemas en producción.

**Perfil de usuario ideal:**  
Ingenieros de plataforma, SRE (Site Reliability Engineers) y DevOps que necesitan
dashboards de observabilidad en tiempo real: latencia de APIs, uso de CPU/memoria,
errores por minuto, logs estructurados. También lo usan analistas de datos cuando
el negocio opera en tiempo real (e-commerce, fintech, logística).

**Modelo:** open source (AGPL-3.0 para Grafana OSS) · Grafana Cloud y Grafana
Enterprise son comerciales.

**¿Cuándo elegirlo sobre Power BI o Tableau?**  
Cuando los datos son series de tiempo de alta frecuencia (métricas cada segundo
o cada minuto), cuando el caso de uso es monitoreo técnico (no reportes de negocio),
o cuando los datos vienen de fuentes de telemetría como Prometheus. Power BI y
Tableau son lentos e inadecuados para streaming o alertas en tiempo real; Grafana
fue diseñado exactamente para eso.

---

## 6. Looker Studio

**Descripción breve:**  
Anteriormente llamado Google Data Studio. Herramienta de BI gratuita de Google,
completamente en la nube, con integración nativa al ecosistema Google: BigQuery,
Google Analytics, Google Ads, Google Sheets, Search Console y más. Permite crear
reportes interactivos y compartirlos con un enlace, igual que un Google Doc.

**Perfil de usuario ideal:**  
Equipos de marketing digital, analistas web o cualquier profesional cuya fuente
principal de datos esté en el ecosistema Google. También es muy popular en agencias
por su facilidad para compartir reportes con clientes sin requerir que el cliente
instale software.

**Modelo:** completamente gratuito (producto de Google) · los datos viven en
servidores de Google.

**¿Cuándo elegirlo sobre Power BI o Tableau?**  
Cuando los datos ya están en Google (BigQuery, Analytics, Sheets) y se quiere
evitar exportar o duplicar datos. La integración es nativa y sin fricción.
También es la mejor opción cuando el presupuesto es cero y se necesita una solución
colaborativa en la nube de inmediato. Limitación principal: las capacidades de
transformación de datos son mucho más básicas que Power Query (Power BI) o
los cálculos de Tableau; para análisis complejos, las otras herramientas son superiores.

---

## Tabla resumen

| Herramienta       | Modelo          | Instala en | Ideal para                       | Fortaleza clave vs BI tradicional     |
|-------------------|-----------------|------------|----------------------------------|---------------------------------------|
| Streamlit         | Open source     | Local/Cloud | Científicos de datos Python      | Integración directa con código Python |
| Plotly Dash       | Open source*    | Local/Cloud | Dashboards altamente personalizados | Control total sobre lógica e interfaz |
| Apache Superset   | Open source     | Servidor   | Equipos con DBA y stack SQL      | BI completo sin costo de licencia     |
| Metabase          | Open source*    | Servidor   | Usuarios no técnicos             | Onboarding en minutos                 |
| Grafana           | Open source*    | Servidor   | Ingeniería y monitoreo           | Series de tiempo en tiempo real       |
| Looker Studio     | Gratuito (SaaS) | Cloud      | Ecosistema Google                | Cero instalación, comparte con enlace |

`*` versión Community open source; versión Enterprise comercial disponible.
