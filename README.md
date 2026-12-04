# 📊 RPA, ETL & Power BI Governance Demo

Pipeline de **Ingeniería de Datos y Business Intelligence** desarrollado en **Python** (`Pandas` / `NumPy`) que genera datasets sintéticos multi-sector, ejecuta limpieza y agregaciones ETL hacia un modelo tipo estrella, y alimenta un **dashboard interactivo** con métricas de automatización (RPA vs. proceso manual), cumplimiento de SLA y simulación de **Row-Level Security (RLS)**.

## 🚀 Demo Interactivo en Vivo
👉 **[Abrir Dashboard Interactivo en Streamlit](https://rpa-etl-powerbi-governance-demo-ktkzrufslyddrxyrbfk6fq.streamlit.app/)**

---

## 🏗️ Flujo del Pipeline

~~~mermaid
flowchart LR
    A[Python Dummy Generator] -->|Registros Sintéticos| B[dim_regiones & fact_operaciones]
    B -->|Pandas: Limpieza & KPIs| C[ETL Transformation Layer]
    C -->|Exportación CSV Consolidado| D[dashboard_resumen.csv]
    D -->|Visualización & RLS| E[Streamlit Dashboard]
~~~

---

## 🛠️ Instalación y Ejecución

~~~bash
# 1. Clonar el repositorio (o descargar el ZIP desde GitHub)
git clone https://github.com/CarlosVanegas427/rpa-etl-powerbi-governance-demo.git
cd rpa-etl-powerbi-governance-demo

# 2. Instalar dependencias
# En Windows (usando el lanzador py):
py -m pip install -r requirements.txt

# En Linux / Mac (o Windows con Python en PATH):
# pip install -r requirements.txt

# 3. Generar datos dummy, ejecutar ETL y lanzar el dashboard local
py src/generate_dummy_data.py
py src/etl_dashboard_metrics.py
streamlit run app.py
~~~

---

## 👨‍💻 Autor

**Carlos Fernando Vanegas Alfonso**  
*Ingeniero de Datos & Especialista en Automatización e Inteligencia Artificial*  
[LinkedIn](https://www.linkedin.com/in/carlos-vanegas-0a2897218/) | [GitHub](https://github.com/CarlosVanegas427)
