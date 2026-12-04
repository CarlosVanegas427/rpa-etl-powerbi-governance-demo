# 📊 Enterprise BI Governance & Dummy Dashboard Pipeline

Pipeline de **Ingeniería de Datos y Business Intelligence** desarrollado en **Python** (`Pandas` / `NumPy`) que genera datasets sintéticos multi-sector, ejecuta limpieza y agregaciones ETL hacia un modelo tipo estrella, y alimenta un **dashboard dummy ejecutivo** con métricas de automatización (RPA vs. proceso manual), cumplimiento de SLA y segmentación lista para gobernanza (**Row-Level Security / RLS**).

---

## 🏗️ Flujo del Pipeline

~~~mermaid
flowchart LR
    A[Python Dummy Generator] -->|5,000+ Registros Sintéticos| B[dim_regiones & fact_operaciones]
    B -->|Pandas: Limpieza, Deduplicación & KPIs| C[ETL Transformation Layer]
    C -->|Exportación CSV Consolidado| D[dashboard_resumen.csv]
    D -->|Visualización & Gobernanza| E[Dashboard Dummy BI + RLS]
~~~

---

## 🛠️ Instalación y Ejecución

~~~bash
# 1. Clonar el repositorio (o descargar el ZIP desde GitHub)
git clone https://github.com/CarlosVanegas427/enterprise-data-governance-bi-pipeline.git
cd enterprise-data-governance-bi-pipeline

# 2. Instalar dependencias
# En Windows (usando el lanzador py):
py -m pip install -r requirements.txt

# En Linux / Mac (o Windows con Python en PATH):
# pip install -r requirements.txt

# 3. Generar datos dummy y ejecutar el ETL del dashboard
py src/generate_dummy_data.py
py src/etl_dashboard_metrics.py
~~~


## 🚀 Demo Interactivo en Vivo
👉 **[Abrir Dashboard Interactivo (Streamlit App)]([https://TU-ENLACE.streamlit.app](https://rpa-etl-powerbi-governance-demo-ktkzrufslyddrxyrbfk6fq.streamlit.app/))**  
*(Incluye selector de roles para probar el funcionamiento de Row-Level Security por región).*

---

## 👨‍💻 Autor

**Carlos Fernando Vanegas Alfonso**  
*Ingeniero de Datos & Especialista en Automatización e Inteligencia Artificial*  
[LinkedIn](https://www.linkedin.com/in/carlos-vanegas-0a2897218/) | [GitHub](https://github.com/CarlosVanegas427)
