import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="BI Governance & RPA Dashboard",
    page_icon="📊",
    layout="wide",
)

# 1. Carga de datos generados por el pipeline ETL
DATA_PATH = "data/processed/dashboard_resumen.csv"


@st.cache_data
def load_data():
  return pd.read_csv(DATA_PATH)


try:
  df = load_data()
except FileNotFoundError:
  st.error(
      f"No se encontró '{DATA_PATH}'. Ejecuta primero los scripts de"
      " generación y ETL."
  )
  st.stop()

# 2. Barra lateral: Simulación de Gobierno de Datos (RLS) y Filtros
st.sidebar.header("🔐 Simulador Row-Level Security (RLS)")
roles_rls = {
    "Director Global (Acceso Total)": None,
    "Gerente Centro (Bogotá)": "Centro (Bogotá)",
    "Gerente Norte (Caribe)": "Norte (Caribe)",
    "Gerente Occidente (Pacífico)": "Occidente (Pacífico)",
    "Gerente Oriente": "Oriente",
}
rol_seleccionado = st.sidebar.selectbox(
    "Vista de Usuario (Rol):", list(roles_rls.keys())
)

df_filtrado = df.copy()
region_forzada = roles_rls[rol_seleccionado]

if region_forzada:
  df_filtrado = df_filtrado[df_filtrado["region_nombre"] == region_forzada]
  st.sidebar.info(f"RLS Activo: restringido a **{region_forzada}**")
else:
  regiones_sel = st.sidebar.multiselect(
      "Filtrar Regiones:",
      options=sorted(df["region_nombre"].unique()),
      default=sorted(df["region_nombre"].unique()),
  )
  df_filtrado = df_filtrado[df_filtrado["region_nombre"].isin(regiones_sel)]

sectores_sel = st.sidebar.multiselect(
    "Línea de Negocio:",
    options=sorted(df["linea_negocio"].unique()),
    default=sorted(df["linea_negocio"].unique()),
)
df_filtrado = df_filtrado[df_filtrado["linea_negocio"].isin(sectores_sel)]

# 3. Encabezado y KPIs Ejecutivos
st.title("📊 Enterprise BI Governance & RPA Analytics")
st.caption(
    "Dashboard interactivo alimentado por el pipeline Python ETL · Demo de"
    " Portafolio"
)

if df_filtrado.empty:
  st.warning("No hay datos para los filtros seleccionados.")
  st.stop()

total_tx = int(df_filtrado["total_transacciones"].sum())
ingresos_totales = df_filtrado["ingresos_totales_usd"].sum()
sla_promedio = (
    df_filtrado["tasa_cumplimiento_sla"] * df_filtrado["total_transacciones"]
).sum() / total_tx

# Cálculo de ahorro de tiempo RPA vs Manual
df_rpa = df_filtrado[
    df_filtrado["canal_procesamiento"] == "Automatizado (RPA/IA)"
]
df_man = df_filtrado[df_filtrado["canal_procesamiento"] == "Manual"]

t_rpa = (
    (df_rpa["tiempo_promedio_min"] * df_rpa["total_transacciones"]).sum()
    / df_rpa["total_transacciones"].sum()
    if not df_rpa.empty
    else 0
)
t_man = (
    (df_man["tiempo_promedio_min"] * df_man["total_transacciones"]).sum()
    / df_man["total_transacciones"].sum()
    if not df_man.empty
    else 0
)
ahorro_pct = ((t_man - t_rpa) / t_man * 100) if t_man > 0 else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Transacciones Procesadas", f"{total_tx:,}")
col2.metric("Ingresos Totales (USD)", f"${ingresos_totales:,.0f}")
col3.metric("Cumplimiento SLA", f"{sla_promedio * 100:.1f}%")
col4.metric("Ahorro Tiempo RPA vs Manual", f"{ahorro_pct:.1f}%")

st.divider()

# 4. Gráficos Principales
c1, c2 = st.columns(2)

with c1:
  st.subheader("⏱️ Tiempo Promedio por Canal (Minutos)")
  tiempo_canal = (
      df_filtrado.groupby("canal_procesamiento")
      .apply(
          lambda g: (
              g["tiempo_promedio_min"] * g["total_transacciones"]
          ).sum()
          / g["total_transacciones"].sum()
      )
      .reset_index(name="Minutos Promedio")
  )
  st.bar_chart(
      tiempo_canal.set_index("canal_procesamiento")["Minutos Promedio"]
  )

with c2:
  st.subheader("💰 Ingresos por Línea de Negocio (USD)")
  ingresos_linea = df_filtrado.groupby("linea_negocio")[
      "ingresos_totales_usd"
  ].sum()
  st.bar_chart(ingresos_linea)

st.subheader("📈 Evolución Mensual de Transacciones")
tendencia = (
    df_filtrado.groupby(["anio_mes", "canal_procesamiento"])[
        "total_transacciones"
    ]
    .sum()
    .unstack(fill_value=0)
)
st.line_chart(tendencia)

# 5. Tabla de Auditoría
with st.expander("🔍 Ver tabla consolidada (Capa Gold / BI)"):
  st.dataframe(df_filtrado, use_container_width=True)
